# 有噪磁观测的单位体积相对熵与确定精度的局部预测

三维最近邻 $\beta_\chi$ 全格零场自由 XY。假设标准柱曲率一致有界及[非零全格距磁极限](../normalization.md)。写 $X_L=\sum_{Q_L}\mathbb E(s_0\cdot s_x)$，$b_L^2=X_L/L^3$，$p=3-2\Delta\in(3/2,2)$，$\alpha=3/p$。取全格逐点高斯报告 $Y_i(\lambda)=\sqrt\lambda\,s_i+W_i$，$W_i$ 为独立二维标准高斯。以下为研究推导，待复核。

## 结论

令 $D_R(\lambda)$ 为一只边长 $R$ 的原格立方体上报告的相对熵，参考是同域的独立标准高斯表。记
$$
        e(\lambda)=\lim_{R\to\infty}R^{-3}D_R(\lambda),\qquad
        v(\lambda)=\mathbb E|\mathbb E[s_0\mid Y(\lambda)]|^2 .
$$
存在同一有限正常数 $P$，使对每个 $t>0$ 有
$$
    \boxed{\quad
       L^3 e(t/X_L)\longrightarrow P t^\alpha,\qquad
       b_L^{-2}v(t/X_L)\longrightarrow 2\alpha P t^{\alpha-1}.
        \quad}                                                      \tag{1}
$$
特别对全部 $\lambda\downarrow0$，以 $r_\lambda=\min\{r:\lambda X_r\ge1\}$ 计，
$$
          e(\lambda)\sim P r_\lambda^{-3},\qquad
          \lambda v(\lambda)\sim2\alpha P r_\lambda^{-3}.            \tag{2}
$$
相对熵按观测的格点体积归一，没有除以该相对熵附近一个可变的对数因子。

取 $v_0(R,\lambda)$ 为在原点只用 $Q_R$ 的报告时的预测平方均值。对固定 $h>0$，$h t^{1/p}\ge1$，
$$
 \boxed{\quad
       \limsup_{L\to\infty} b_L^{-2}\big[v(t/X_L)
                    -v_0(\lfloor hL\rfloor,t/X_L)\big]
          \le C t^{\alpha-1}(h t^{1/p})^{-1/2}.
        \quad}                                                      \tag{3}
$$
左侧差量也是两个后验均值的均方距离。这里的单点精度固定在所给值，不用在一个精度区间取均值。$C$ 不依赖 $h,t$。还有给定远端真角的版本，见下文。

## 熵率和面积误差

体积中不交子集报告的相对熵具有超可加性，因为联合相对熵减去边缘之和等于各组的总相关熵。且 $D_R(\lambda)\le R^3\lambda/2$，先给足原格自旋即可。以固定边长盒铺大盒，舍掉边缘，得到 $e(\lambda)$ 存在且为各 $R^{-3}D_R(\lambda)$ 的上确界。反向按顺序给出这些小盒，每一盒相对熵之外多付与此前报告的互信息，用[面积律 (1)](area.md#上界)得
$$
        0\le e(\lambda)-R^{-3}D_R(\lambda)
              \le C R^{-3}(1+R/r_\lambda)^2,\qquad0<\lambda\le1 .
                                                                    \tag{4}
$$
这里边长与半径只差常数倍，$r_\lambda\asymp l_\lambda$ 由[全列尺度](bulk.md#全格距极限下的尺度)。可直接取大盒边长为 $R$ 的整数倍。又 $e(\lambda)\asymp r_\lambda^{-3}$，由同一谱和估计在 $R\gg r_\lambda$ 上给出。

## 固定体积的极限

对每个固定 $k,t>0$，
$$
          D_{\lfloor kL\rfloor}(t/X_L)\to D(k,t),\qquad
                         D(k,t)=D(1,k^p t).                         \tag{5}
$$
说明第一式。取物理边长 $k$ 的整盒，用 $\sqrt{L^3}$ 乘格胞指标作正交基，嵌入稍大固定盒的实双分量 $L^2$。可在余下坐标添独立纯噪声。信号协方差算子 $C_L$ 是分片常数核，在点上对应 $tL^3G(x-y)/(2X_L)$ 乘单位阵。由[严格端点和二点局部平方收敛](../endpoint/strict.md)，$C_L$ 在 Hilbert–Schmidt 范数下收敛，盒边格胞舍入不影响此结论。

取一列光滑正交基，令 $\Pi_j$ 为前 $j$ 枚的投影。由[删去正交方向 (5)](spectrum.md#一组读数改成独立纯噪声)，原相对熵减去只读 $\Pi_j$ 后的相对熵在零与
$$
               C\|(I-\Pi_j) C_L(I-\Pi_j)\|_{\rm HS}
                                   \sqrt{\operatorname{Tr}\log(1+C_L^2)}
$$
之间。这个应用可在格胞张成空间与 $\Pi_j$ 像的有限维和空间中进行。故在先送 $L$ 再送 $j$ 时损失趋零。固定投影的信号向量依分布收敛，测试截到盒内可先按二阶矩逼近。因为归一化后协方差算子范数一致有界，(1) 所用[有号源估计](../smoothing/signed.md)还给出每个固定维数下的一致高阶矩。加标准高斯后，密度逐点收敛、有统一上界。其对数绝对值由 $C_j(1+|y|^2)$ 控制，下界只须对固定方差有界的信号在一个大球内积分。因此固定投影的相对熵也收敛。这证明第一式，并将极限确定为所有有限投影极限的上确界。

第二式也可不作连续白噪声的换元。把格边 $\lfloor kL\rfloor$ 本身作为新 $L$，其精度参数改为 $tX_{\lfloor kL\rfloor}/X_L\to k^p t$。第一式在参数的紧区间内部局部一致，因相对熵对精度凸，有限极限连续。故有 (5)。

## 单一常数和导数

固定 $t,k>0$，在 (4) 取 $R=\lfloor kL\rfloor$，用正则变化 $r_{t/X_L}/L\to t^{-1/p}$，得
$$
        \limsup_{L\to\infty}
          \left|L^3 e(t/X_L)-k^{-3}D(k,t)\right|
                        \le C k^{-3}(1+k t^{1/p})^2 .
$$
令 $k\to\infty$，可知左端第一个数列有极限，且等于 $\lim_{k\to\infty} k^{-3}D(1,k^p t)$。换元 $k'=kt^{1/p}$，得到 $P t^\alpha$，$P$ 即 $t=1$ 时的极限。由 (4) 后的两侧阶数比较，$0<P<\infty$。这也证明对每个 $t,k>0$ 的定量式
$$
              0\le P k^3t^\alpha-D(k,t)
                                \le C(1+k t^{1/p})^2 .              \tag{6}
$$

在每个有限盒，$2 R^{-3}D_R'(\lambda)$ 是对所有点的磁化预测平方均值再平均。送 $R\to\infty$ 得 $v(\lambda)$，因为每项不超过全格值，而至盒外至少 $n$ 的点可以只用各自半径 $n$ 范围的报告，最后送 $n\to\infty$ 用条件期望鞅。故
$$
         2e'_-(\lambda)\le v(\lambda)\le2e'_+(\lambda)
$$
由有限盒凸性即得。将每个量放在 $t/X_L$ 处，以 $t\pm\delta$ 的两条弦夹住，极限函数可微，便给 (1) 第二式。最后 $\lambda X_{r_\lambda}\to1$，由 $X_{r+1}/X_r\to1$。两种收敛均局部一致，第一项用凸性，第二项用预测随精度不减，故可取 $L=r_\lambda$ 得 (2)。

## 确定精度

取 $R=\lfloor hL\rfloor$，边长 $R$ 的盒中每个点相对本盒的预测平方均值都至多 $v_0(R,\lambda)$，由平移后所有报告仍在 $Q_R$。故对 $0<\delta\le1/2$，
$$
        \frac{v_0(R,\lambda)}2
            \ge\frac{D_R(\lambda)-D_R((1-\delta)\lambda)}
                            {R^3\delta\lambda}
            \ge\frac{e(\lambda)-e((1-\delta)\lambda)}
                            {\delta\lambda}
                    -\frac{C(1+R/r_\lambda)^2}{R^3\delta\lambda}.
$$
在 $\lambda=t/X_L$ 先送 $L$，与 (1) 相比，预测的相对误差至多
$$
             C\left(\delta+\frac{1}{\delta h t^{1/p}}\right)
                     \qquad (h t^{1/p}\ge1).
$$
取 $\delta=\tfrac12(h t^{1/p})^{-1/2}$ 即得 (3)。

## 远端的局部影响

令 $H$ 为固定比例的原格立方壳或长方体，格边与 $L$ 同阶，$E$ 为相距至少 $cL$ 的内外真端点表。设 $Q_R(i)\subset H$，$R=\lfloor hL\rfloor$，$0<h<c/10$。写
$$
     m_i=\mathbb E[s_i\mid E,Y_H(t/X_L)],\qquad
     m_i^{\rm loc}=\mathbb E[s_i\mid Y_{Q_R(i)}(t/X_L)] .
$$
则对 $h t^{1/p}\ge1$，有
$$
    \boxed{\quad
       \limsup_{L\to\infty} b_L^{-2}\mathbb E|m_i-m_i^{\rm loc}|^2
                 \le C t^{\alpha-1}(h t^{1/p})^{-1/2}.
        \quad}                                                      \tag{7}
$$
位置可随格距改变，常数可依赖原有隙几何。右侧与全格预测相比节省固定幂次。

证明中将整套原资料平移，使 $i$ 可落在一只边长 $R$ 的固定盒 $Q$ 内的每个点。选 $Q$ 以 $i$ 为中心。所有这些平移都可由同一套扩大后的资料 $E',Y_{H'}$ 降级，$H',E'$ 分别向外增补宽 $2hL$ 的区域，仍有正比例间隙。固定 $\lambda=t/X_L$，对于 $u\in[\lambda,(1+\delta)\lambda]$，给定
$$
                 Z=(E',Y_{H'\setminus Q}((1+\delta)\lambda))
$$
再给 $Y_Q(u)$，可模拟所需每一份平移资料。按条件均值的二阶收缩，$m_i$ 的平方均值至多为使用这些资料时 $Q$ 内的逐点平均预测平方。将 $u$ 积分，有
$$
       \tfrac12\mathbb E|m_i|^2
            \le\frac{D_R((1+\delta)\lambda)-D_R(\lambda)
                 + I(Z:Y_Q((1+\delta)\lambda))}
                            {R^3\delta\lambda} .
$$
确实给定 $Z$ 的相对熵导数仍为相同条件下的预测平方和之半，低端的互信息非负可丢。最后一项由[面积律 (1)](area.md#上界)至多为 $C(1+R/r_\lambda)^2$。按 (4) 和 (1) 比较上侧弦，仍有上一节的相对误差。减掉 $m_i^{\rm loc}$ 的平方均值，用 (3) 与正交性即得 (7)。

(7) 逐点控制远端对预测的额外作用，只在精度尺度上给相对小量。将其乘上全部位置并积分到无穷还不足以证明[真实响应尾](../pressure/response.md#结论)。
