# 真实协方差给出的观测熵与线性后验谱

取中心化随机向量 $X\in\mathbb R^n$，协方差 $\Sigma$，满足
$$
            \log\mathbb E e^{u^{\mathsf T}X}
                          \le K\,u^{\mathsf T}\Sigma u
                         \qquad(u\in\mathbb R^n).                   \tag{1}
$$
在三维 $\beta_\chi$ 全格零场自由 XY 上，只要标准柱曲率一致有界，任一有限点表及其任意确定线性滤波都满足 (1)，见[有号源的真协方差界](../smoothing/signed.md)。此处不要求全格距磁极限或二点正则变化。以下为研究推导，待复核。

## 报告相对熵

读 $Y=AX+W$，$W$ 为任意维独立标准高斯。写
$$
    B=\Sigma^{1/2}A^{\mathsf T}A\Sigma^{1/2},\qquad
    \Phi(B)=\operatorname{Tr}\frac{B^2}{1+B},\qquad
    \Omega(B)=\operatorname{Tr}\log(1+B^2).
$$
$\gamma$ 为相应维数的标准高斯。常数只依赖 $K$，有
$$
    \boxed{\quad
           D(\mathcal L(Y)\Vert\gamma)
               \asymp \Phi(B)
               \asymp\mathbb E|\mathbb E[AX\mid Y]|^2 .
           \quad}                                                   \tag{2}
$$
下界不需 (1)。与同均值同协方差的高斯比较，
$$
        D(\mathcal L(Y)\Vert\gamma)
                 \ge\tfrac12\operatorname{Tr}(B-\log(1+B)).
$$
逐标量 $x\ge0$，$x-\log(1+x)=\int_0^x t/(1+t)\,dt$ 与 $x^2/(1+x)$ 可比。

取 $C=A\Sigma A^{\mathsf T}$，非零特征值与 $B$ 相同。将 $Y$ 分为 $C$ 特征值不超过 $c_0$ 的 $Y_-$ 和其余 $Y_+$，$c_0$ 充分小。前者信号记为 $S$，协方差为 $C_-$。若 $S'$ 为独立副本，按似然二次矩、(1) 和高斯线性化，
$$
 \begin{aligned}
      D(\mathcal L(Y_-)\Vert\gamma_-)
            &\le\log\mathbb E e^{S\cdot S'}
              \le\log\mathbb E e^{K S^{\mathsf T}C_- S}\\
            &=\log\mathbb E_{S,G}
                           e^{\sqrt{2K}G^{\mathsf T} C_-^{1/2} S}
              \le\log\mathbb E_G e^{2K^2 G^{\mathsf T} C_-^2 G}\\
            &=-\tfrac12\log\det(1-4K^2 C_-^2)
              \le C_K\operatorname{Tr} C_-^2 .
 \end{aligned}
$$
$G$ 为独立标准高斯，$4K^2c_0^2\le1/2$。后者即使先给足 $X,Y_-$，再按真实资料平均，相对纯噪声也只付 $\tfrac12\operatorname{Tr} C_+$，至多 $C_K\Phi(B)$。链式公式即得上界。

将 $A$ 换为 $\sqrt s A$ 后，相对熵对 $s$ 的导数是 $\tfrac12\mathbb E|\mathbb E[AX\mid \sqrt s AX+W]|^2$，且导数不减，见[报告相对熵导数](../entropy/posterior.md#两类观测)。在 $s=1$ 以 $s=0,2$ 的弦夹住导数，$\Phi(2B)\le4\Phi(B)$，得到 (2) 的第二项。

## 附加资料和任意预测

令 $E$ 为任意附加资料，$W$ 独立于 $(E,X)$。记 $M=\mathbb E[X\mid E,Y]$，
$$
              H=\Sigma^{-1/2}(\mathbb E MM^{\mathsf T})\Sigma^{-1/2}
$$
在 $\Sigma$ 的值域上计算。则
$$
 \boxed{\quad
       \frac B{1+B}\preceq H\preceq I,\qquad
       \operatorname{Tr} H^2
                \le C_K\big[I(E:X)+\Omega(B)\big].
           \quad}                                                   \tag{3}
$$
特别对任意确定矩阵 $F$ 有
$$
       \mathbb E|FM|^2\le
           C_K\|F\Sigma F^{\mathsf T}\|_{\rm HS}
                          \sqrt{I(E:X)+\Omega(B)} .                  \tag{4}
$$
$F$ 的行数及 $E$ 的字母数不出现。下端矩阵界仅用 $Y$ 的最佳线性预测，上端由二阶收缩。

先证 (4)。将 $C$ 的分割点改取一。$Y_+$ 与 $X$ 的互信息至多 $\tfrac12\operatorname{Tr}\log(1+C_+)$，因为高斯在相同协方差下使熵最大。因此
$$
                   I(E,Y_+:X)\le I(E:X)+C'\Omega(B),
$$
给定 $X$ 后 $E,Y_+$ 独立。在 $Y_-$ 上追加独立的 $Z=\sqrt u FX+W'$，$u>0$。以 $(E,Y_+)$ 为已给资料，$Y_-,Z$ 相对纯噪声的条件相对熵不小于
$$
                    \tfrac u2 \mathbb E|FM|^2,
$$
由链式公式，只取 $Z$ 给定现有资料的均值平方即得。另一方面，这份条件相对熵至多是无条件的 $Y_-,Z$ 报告相对熵加 $I(E,Y_+:X)$，因为相应交叉互信息至多为后者。故 (2) 给
$$
    \tfrac u2\mathbb E|FM|^2
         \le C_K\big(\Phi(B_-+u\Sigma^{1/2}F^{\mathsf T}F\Sigma^{1/2})
                                     +I(E:X)+\Omega(B)\big).
$$
$B_-$ 是 $B$ 在特征值不超过一处保留的部分。正半定矩阵 $P,Q$ 有
$\Phi(P+Q)\le2\Phi(P)+2\Phi(Q)$，因为 $x^2/(1+x)$ 凸，在和的特征基逐个用标量 Jensen 再取迹即可。$\Phi(B_-)\le C'\Omega(B)$，余项至多 $u^2\operatorname{Tr}[(F\Sigma F^{\mathsf T})^2]$。优化 $u$ 得 (4)。最后取 $F=H^{1/2}\Sigma^{-1/2}$，则 (4) 左侧为 $\operatorname{Tr}H^2$，右侧第一个范数为 $\sqrt{\operatorname{Tr}H^2}$，给出 (3)。

## 一组读数改成独立纯噪声

取任意正交投影 $Q$ 于报告空间，令 $Y_0=(1-Q)Y$，$C=A\Sigma A^{\mathsf T}$。允许两类观测的信号部分任意相关。以 $\gamma_Q$ 表 $Q$ 的值域内标准高斯。有
$$
 \boxed{\quad
       D(\mathcal L(E,Y_0,QY)\Vert
                          \mathcal L(E,Y_0)\otimes\gamma_Q)
          \le C_K\|QCQ\|_{\rm HS}
                              \sqrt{I(E:X)+\Omega(B)} .
        \quad}                                                      \tag{5}
$$
以 $E,Y_0$ 为起始资料，只在 $Q$ 的信号上将振幅从零加至一。按 (2) 中的导数公式及凸性，左侧至多 $\tfrac12\mathbb E|QAM|^2$，用 (4) 即得。故删去 $Q$ 上全部报告的互信息损失也有此界，联合总变差的平方同样。上界中只保留 $QCQ$，不需分别估计与保留坐标的交叉矩阵。

$\Omega$ 在高特征值上的对数一般不能换成每维固定常数。取 $X$ 为 $n$ 枚独立公平号，只给一维 $\sum_{j=1}^n 4^{n-j}X_j$ 加标准高斯。(1) 的 $K$ 为绝对常数。对 $j\le n/2$，先贪心判高位再减去高位，除去 $|W|>4^{n/2}/4$ 的事件，全部这些号正确，因各位以后的权重和小于本位的三分之一。故 $H$ 的前一半对角元都趋一，$\operatorname{Tr}H^2\gtrsim n$，而 $B$ 只有一个非零特征值。这个例子只说抽象的 (1)，没有断言 XY 取遍此类行为。
