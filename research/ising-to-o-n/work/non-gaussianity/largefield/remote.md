# 一枚任意弱磁腿的四点误差在三张位置表上平方趋零

**研究推导，待复核。** 三维最近邻零场球面，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的偶周期热力学极限。取 W 和可积二荷纪录，使用[主磁窗](pressure.md#记号和结论)的单位。磁核 $K_{ij}=\mathbb E Y_i^1Y_j^1$ 在立方盒内有算子范数一，$Kv=v>0$，$\|v\|=1$。令 $U$ 是图上任意非负磁窗，读一个实轴，系数中可含自旋定标。支撑和到盒子的距离不受限制。记
$$
         k_i=\mathbb E U^1Y_i^1,\qquad c=\|k\|_2 .
$$
这里写 $U^a$ 表同一窗读第 $a$ 轴。以下平方和只在主盒内。

## 结论

对任何实坐标色 $a,b,d,e$，
$$
  \boxed{\qquad
    \left(\sum_{i,j,l}
       |\operatorname{cum}(U^a,Y_i^b,Y_j^d,Y_l^e)|^2\right)^{1/2}
                                  =o(c).
       \qquad}                                                      \tag{1}
$$
误差一致于 $U$。特别可把三根内部腿用任意确定三阶实张量收缩，付其 Frobenius 范数，不要求是少数乘积窗之和。若 $c=0$，左边也为零，由下文的半正定界即得。该结论与[单弱腿的逐配对比较](../arrival/linear.md#结论)所用的度量不同。后者允许任意多个内部端点，同时用有界乘积窗测试。下文保留三枚端点的全部并列选择，特别允许三个坐标彼此依赖。

## 一个矩阵估计

先给出将单侧谱界转为二范数小量的步骤。考虑有限维实对称随机矩阵 $M$，维数可趋于无穷。设 $D$ 为确定半正定矩阵，
$$
     \operatorname{tr}D\le C,\quad \|D\|_{\rm op}=o(1),\quad
     M=L+L^{\mathsf T},\quad L^{\mathsf T}L\preceq C D .
$$
假定 $\|\mathbb E M\|_{\rm F}\to0$，且
$$
       M\preceq K_0+R,\quad K_0,R\succeq0,\quad
                     \operatorname{tr}R\le C ,
$$
其中 $R$ 可随机，$K_0$ 的特征值在二范数下有统一小尾，且 $\|K_0\|_{\rm F}$ 有界。则
$$
                     \mathbb E\|M\|_{\rm F}^2\longrightarrow0 .     \tag{2}
$$
概率期望也可换成总质量至多一的积分，补一个零矩阵即可。

令 $M=M_+-B$ 为正负部分。先有 $\|M\|_{\rm op}=o(1)$、$\|M\|_{\rm F}\lesssim1$，都是逐份的统一界。因此
$$
     \|M_+\|_{\rm F}^2
          \le\operatorname{tr}(M_+ K_0)
                        +\|M\|_{\rm op}\operatorname{tr}R=o(1).
$$
第一项先用有限秩再取小尾。于是 $\|\mathbb E B\|_{\rm F}=o(1)$。不能直接在这里给 $B$ 取迹。

将 $D$ 在 $(\lambda_j/2,\lambda_j]$ 的谱投影记作 $P_j$，$\lambda_j=C_0\,2^{-j}$、$j\ge0$，$C_0$ 覆盖最大特征值。以 $Q_j$ 表所有不超过 $\lambda_j$ 的谱投影之和，含零空间。置
$$
           T_j=Q_j M P_j,\qquad
        E=\sum_j \frac{T_j T_j^{\mathsf T}}{\sqrt{\lambda_j}} .
$$
只有非空 $P_j$ 需要计算。$M$ 在零空间上的压缩为零，故
$$
    \tfrac12\|M\|_{\rm F}^2
       \le\sum_j\|T_j\|_{\rm F}^2\le\|M\|_{\rm F}^2,\qquad
                    \|T_j\|_{\rm op}\lesssim\sqrt{\lambda_j}.
$$
最后一式对 $L$ 用右投影，对 $L^{\mathsf T}$ 用左投影。特别 $\|E\|_{\rm F}\lesssim1$。确实算平方迹时，$j\le l$ 用第 $j$ 项的迹和第 $l$ 项的算子范数，上界
$$
           C\sum_j\|T_j\|_{\rm F}^2
                      \sum_{l\ge j}\sqrt{\lambda_l/\lambda_j}
                           \lesssim1 .
$$

用矩阵元内积写 $\sum_j\|T_j\|_{\rm F}^2=\sum_j(M,T_j)$。正部贡献至多 $\|M_+\|_{\rm F}\|M\|_{\rm F}$，趋零。负部用 $T_j=T_jP_j$，在 $B^{1/2}P_j$ 与 $B^{1/2}T_j$ 间作加权 Cauchy，
$$
       \sum_j |(B,T_j)|
           \le\left(\sum_j\sqrt{\lambda_j}\operatorname{tr}P_j B
                \right)^{1/2}(\operatorname{tr}BE)^{1/2}.
$$
后因子有界。前因子平方的期望至多
$\sqrt{2\operatorname{tr}D}\,\|\mathbb E B\|_{\rm F}\to0$。这就证明 (2)。按谱切出的三角部分须取自 $M$ 本身，正负部分不必满足原来的单侧列界。

## 三个内部位置

把盒看成概率空间 $\pi_i=v_i^2$，写
$$
       Z_i=Y_i/v_i,\qquad G_{ij}=K_{ij}/(v_i v_j),\qquad
                         p_i=k_i/(cv_i).
$$
将 $U$ 除以 $c$，仍记作 $U$。于是 $\int p^2\,d\pi=1$，$\int G_{ij}d\pi_j=1$，$(G_{ij})$ 在 $L^2(\pi)$ 上与 $K$ 酉等价。以下核、迹、积分都按 $\pi$，包括对任意子集的压缩。由[可积纪录的核界](../harmonic/cell.md#低空间模式与一层内部的符号簇)，
$$
           G_{ij}\le C\left(\frac R{1\vee|i-j|_\infty}\right)^\rho,
               \qquad \sup_i \int G_{ij}^2d\pi_j\le C ,
                  \qquad 1<\rho<3/2 .                              \tag{3}
$$
第一式在盒尺度处只需常数上界。特征值有统一的平方小尾。

取[四点的两对形式](../summable/average.md#两对变量的正性) $S$，置
$$
   R_i(j,l)=S(U,Z_i\mid Z_j,Z_l),\qquad
   A_l(i,j)=\mathbb E[U^1 Z_l^1 Z_i^2 Z_j^2],\qquad
   M_l(i,j)=R_i(j,l)+R_j(i,l).
$$
这里 $Z_i^2$ 是第二分量。两对形式的定义是
$$
  2R_i(j,l)=p_j G_{il}+p_l G_{ij}-A_j(i,l)-A_l(i,j).
$$
于是
$$
       M_l=p_l G+R_l-A_l,\qquad R_i\succeq0,\qquad A_l\succeq0.      \tag{4}
$$
$R_i$ 用[两交叉配对 (1)](../../continuity/cut.md#两个交叉配对)，$A_l$ 给定第一轴绝对值及其它各轴，第一轴条件 Ising 的两点非负。并且
$$
      R_i(j,j)\le p_j G_{ij},\qquad
      |R_i(j,l)|^2\le p_j G_{ij}\,p_l G_{il},\qquad
                     \sup_i\operatorname{tr}R_i\lesssim1 .          \tag{5}
$$
第一式由 $A_j$ 逐项非负，第二式是 Gram 比较，第三式用 (3)。这些关系在 $c=0$ 时可直接保留未除 $c$ 的形式，全部 $R_i$ 都为零。

令 $D=\int R_i\,d\pi_i$，有
$$
                \operatorname{tr}D\lesssim1,\qquad
                          \|D\|_{\rm op}=o(1).
$$
确实对 $|u|\le1$ 的列，$(u,Du)=S(U,M\mid Z(u),Z(u))=O(\tau)$，其中 $Z(u)=\sum_j\pi_j u_j Z_j$。用[单弱腿的逐配对比较 (2)](../arrival/linear.md#结论)，三枚内部端窗都由 $v$ 支配，外腿响应是 $\int p\,d\pi\le1$，故对有号 $u$ 拆正负即可。上式的 $M$ 是原主磁窗。另一方面 $D(j,j)\le p_j$。对任意单位列 $x$，令 $x_>$ 为限制在 $|x|>H$ 的部分。则
$$
         (x_>,D x_>)\le\left(\int |x_>|\sqrt p\,d\pi\right)^2
            \le\int_{\{|x|>H\}}p\,d\pi\le H^{-1}.
$$
先取固定 $H$ 再放开，即证算子范数结论。

## 交换一个位置

先固定大数 $b$ 和小数 $a>0$。在 $p\le b$ 内取两个确定集合 $J,E$，两集合间距离至少 $aR$。对 $l\in J$ 将 (4) 压缩到 $E$，用 (2) 时按 $d\pi_l$ 积分。令
$$
                        L_l(i,j)=R_i(j,l),\qquad i,j\in E .
$$
由 (5)，对任意支在 $E$ 的实列 $x$，
$$
       \|L_l x\|^2
           \le\int_E R_i(l,l)\,(x,R_i x)\,d\pi_i
           \le C_{a,b}(x,D x).
$$
因此可用 $D$ 在 $E$ 的压缩作 (2) 的确定矩阵。并且
$$
  \left\|\int_J L_l\,d\pi_l\right\|_{\rm F}^2
      \le \int_E\|R_i\mathbf1_J\|^2\,d\pi_i
      \le C(\mathbf1_J,D\mathbf1_J)=o(1),
$$
因 (5) 的迹界。这一步用的是全盒上的 $D$。由 (4)，$M_l\preceq bG+R_l$ 在 $E$ 上成立，压缩不增加特征值的平方尾。故 (2) 的全部条件成立，
$$
              \int_{E\times E\times J}|M_l(i,j)|^2\,
                            d\pi_i d\pi_j d\pi_l=o(1).
$$

按直径至多 $aR$ 的有限分盒取 $J$，令 $E$ 避开它的 $aR$ 邻域，仍各自限制在 $p\le b$。在三个点互距至少 $3aR$ 且 $p$ 都不超过 $b$ 的部分，对三种次序应用上式，由
$$
               2R_i(j,l)= M_l(i,j)+M_j(i,l)-M_i(j,l)
$$
可得 $R_i(j,l)$ 的平方积分趋零。

最后 (5) 第二式右端在 $p$ 超过 $b$ 的部分积分至多 $C/b$。若大的是 $p_i$，用 (5) 末式和 $\pi\{p>b\}\le b^{-2}$，若大的是 $p_j$，先积 $l$ 和 $i$，用 $\int G_{ij}d\pi_i=1$、$\int_{p>b}p\,d\pi\le b^{-1}$。$p_l$ 同理。在 $p\le b$ 时再用 (3)，三点中有两个距离小于 $3aR$ 的部分上极限随 $a\downarrow0$ 消失。例如 $j,l$ 接近时先积 $i$，两核的乘积积分有统一常数界。故全表有
$$
                      \int |R_i(j,l)|^2\,d\pi^{\otimes3}\to0 .
$$
由 (4) 得各指定配对的差都按相同方式趋零。按球面对称性复原实色，并去掉 $v_i$ 和 $c$ 的归一化，即得 (1)。整个证明没有对单个弱端的密度 $p$ 要求二次范数有界以外的紧性。
