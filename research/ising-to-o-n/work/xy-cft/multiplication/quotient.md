# 用低一阶的轴配对选驻定插入

**驻定代数上的推导，待复核。** 用[形式提升](../relative/lift.md)、[平移商](../weakform/digit.md)与[整格势](../modulus/packet.md)的记号。以下把真实的根梯度核从高阶标记中消去。只需要每次取导数以后所在代数上的轴配对，不用尚在证明中的高一阶互易。真实维三方向可能有零响应子空间，推导不把它预设为零。

## 中心的核是直和项

取实有限维交换局部代数 $B$，极大理想 $\mathfrak n$ 幂零，剩余域实。也可取这些数据的复化，保留双线性型。用 $X$ 表立方群和内部带符号置换不变的 $\mathcal S_\infty$，即各有限实矩及多项式层权的交。令 $Z=\ker(\partial:X\to L^2(q)^{\rm alph})$，$\partial$ 是[真实根梯度](../modulus/letter.md#梯度和反向条件期望)，$Z_B=Z\otimes B$。零梯度逐系数定义，故这是**固定**子空间的扩标量。

采用下列整格谱输入。写 $\mathscr P=\sum_{j\in J_b}\mathscr L\tau_j$，$\Pi$ 为它在实部特征值一附近的总谱投影，$\Pi_0$ 是未扰投影。要求
$$
 \begin{gathered}
     \mathscr P Z_B\subset Z_B,\qquad
     \Pi Z_B\subset Z_B,\qquad
     \Pi_0=U_3^{\rm cell}J_3,\qquad
     \Pi\bmod\mathfrak n=\Pi_0,\\
     \Xi=\mathscr J_3|_{\operatorname{im}\Pi}:
            \operatorname{im}\Pi\xrightarrow{\ \sim\ }E\otimes B,\qquad
     \Xi\mathscr P=U_E\Xi\quad\text{在 }\operatorname{im}\Pi .
                                                                    \tag{1}
 \end{gathered}
$$
这里 $E=\mathcal E_3$，$U_3^{\rm cell}$ 表[整格的真实右逆](../modulus/packet.md#结论)，$U_E$ 表[局部标签 (7)](../relative/lift.md#驻定有限代数的标记)中的倍率，$U_E=\exp((\log b)N_E)$。并用 $(\mathscr P-1)^{-1}$ 在 $\ker\Pi$ 上存在且保持其中零梯度的结论。关于 [整格势的各有限矩版本及正式变分](../relative/variation.md)，这里取 (1) 所列性质。特别地，$\Xi\bmod\mathfrak n$ 在实中心上就是 $J_3$。本页也可单独用作以 (1) 和该逆为输入的代数引理。

记
$$
         K=\Xi(\operatorname{im}\Pi\cap Z_B),\qquad
         K_0=\ker(\partial U_3^{\rm cell})\subset E .
$$
则 $K$ 是 $E\otimes B$ 的自由直和项，模 $\mathfrak n$ 恰为 $K_0$，且 $U_E K\subset K$。为证，取
$$
         C=\Pi\Pi_0+(1-\Pi)(1-\Pi_0).
$$
有 $\Pi C=C\Pi_0$，$C-1$ 提高幂零阶，故 $C^{-1}$ 是有限和。$\Pi_0$ 也保持 $Z_B$，由实部的核保持再扩标量。于是 $C,C^{-1}$ 都保持 $Z_B$。所以 $\Xi C U_3^{\rm cell}$ 在 $E\otimes B$ 上可逆，实部为恒等，并把 $K_0\otimes B$ **满射**到 $K$。不变性由 (1) 得到。[同核公式 (2)](contact.md#维三磁响应与真实根方向有同一个核)还给 $K_0=\ker\mathcal V$。以上直和性并非由“坐标模 $\mathfrak n$ 消失”推出，后者对一般幂零代数中的子模不足够。

## 驻定根有严格驻定的中心代表

假定 $E\otimes B$ 已有对称双线性型 $H$，实部为真实轴配对，且
$$
              H(U_Eu,v)=H(u,U_Ev).
$$
因真实配对正定，限制在 $K_0$ 上非退化。即使 $B$ 或方向复化，$K_0$ 来自实空间，复化后的限制仍非退化。取 $K_0$ 的一组实基经上一节同构送成列矩阵 $T$。于是 $T^\mathsf tHT$ 行列式实部非零，可令
$$
    \pi_\perp=1-T(T^\mathsf tHT)^{-1}T^\mathsf t H,\qquad
          E\otimes B=K\oplus K^{\perp_H}.
$$
空核时取 $\pi_\perp=1$。由于 $U_E$ 对 $H$ 自伴又保持 $K$，正交补不变，$\pi_\perp$ 与 $U_E$ 交换。由刻画可知 $\pi_\perp$ 与基的选择无关，所有输入按代数商截断相容时它也相容。

设势 $r\in X\otimes B$ 满足 $\partial(\mathscr P-1)r=0$。则 $(1-\Pi)r\in Z_B$，由 (1) 后的逆作用于 $(1-\Pi)(\mathscr P-1)r$ 得到。定义
$$
 \boxed{\qquad
        V=\pi_\perp\Xi\Pi r,\qquad R=\Xi^{-1}V,\qquad
           \partial R=\partial r,\quad
           \mathscr P R=R,\quad N_E V=0 .
        \qquad}                                                       \tag{2}
$$
确实 $\Pi r-R\in Z_B$ 由 $K$ 的定义得到。又
$(U_E-1)V=\pi_\perp\Xi\Pi(\mathscr P-1)r=0$，取有限对数即得。这里选择 $R$ 时只变动零根梯度的势。只要已知零梯度给零后验插入，便不改任何驻定导数。

特别地，在[轴配对的逐阶归纳](../weakform/axis.md#一阶响应的输入)中，从 $A_j$ 上的驻定根势求导，$B=A_{j-1}$，$r$ 是势导数。此时所用 $H$ 是 **$K^{j-1}(0,e;\cdot,\cdot)$**，由前一级 Ward 已给自伴性，$j=1$ 时直接用共形基场。故 (2) 恰给积分插入所需的 $N_EV=0$。如果只知道当前阶未证的轴互易，不能将其放进该步。

## 由轴配对送回降维截面

还可保留一般切向。记
$$
           W(\partial r)=\pi_\perp\Xi\Pi r .
$$
它良定义，且若 $L(\partial r)=\partial\mathscr P r$，则
$$
                    WL=U_EW.                                       \tag{3}
$$
实部 $W_0$ 在真实驻定根子空间上单射。事实上这子空间由 $\partial U_3^{\rm cell}E$ 给出，$W_0\partial U_3^{\rm cell}$ 是 $E$ 到 $K_0^\perp$ 的正交投影。故 $H(W\cdot,W\cdot)$ 的实部在该根子空间上正定。

若在同一代数上有截面切向 $S$ 与余核嵌入 $I$ 取值于上述根空间，且先微分再取商的矩阵 $D$ 满足 $ID=(L-1)S$，取 $\widehat K=WS,\widehat L=WI$。则
$$
        \widehat L D=(U_E-1)\widehat K,\qquad
       H(U_E\widehat Ku,\widehat Kv)=H(\widehat Ku,U_E\widehat Kv).
$$
这就是[固定两点的比较 (6)](../relative/README.md#固定两点的比较)。若 $S_0$ 单射到真实驻定根子空间，且 $I_0(u,0)=S_0u$，所得常数配对在全部截面方向上正定。更一般时只需在实际峰方向上检验这项。此处的论证对任意已给轴自伴性的截断代数成立；从一条形式弧只得到该弧上的式子，不自行推出整个驻定理想商上的互易。

在[一元弧可分开的实代数](../weakform/jet.md#只取能被一元弧分开的商) $\mathcal B_m$ 上，一旦 $\mathscr L$、截面列及标记二点依系数代入相容，则可以逐弧先做 (2) 的归纳再统一取 (3)。确实，模实部给定的谱投影按幂零扰动的有限预解和计算，故 $\Pi,\Xi,C$ 与代入交换。$K_0$ 取同一实基，$T=\Xi C U_3^{\rm cell}|_{K_0}$ 也与代入交换。归纳完成后，各条弧上的自伴性给 $\mathcal B_m$ 上的自伴性，因为该代数单射进有限条弧的直积。用这时的共同二点 $H$ 算 $T^\mathsf tHT$ 的逆及 $\pi_\perp$，两者都投到各弧对应的结果。故 (3) 的配对在这些弧上确实来自**同一份** $\mathcal B_m$ 矩阵，常数项只由实部输入决定。逐弧求导时使用的低一阶代表不必先拼成 $\mathcal B_m$ 上的导数。
