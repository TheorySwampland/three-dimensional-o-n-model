# 无柱界时原格低能上的有限角旋转

**原格推导，待复核。** 采用[截断荷与原格交换子](discrete.md)的假设及记号。$\lambda>0$ 是固定的**格步**能量，$\psi,\zeta$ 的能量转移支撑窄于 $\lambda/16$。固定 $g\in C_c^\infty((-c/8,c/8))$ 实，$\int g=1$。以下是有界自伴算子及其实际酉群，
$$
                Q_R(g)=\int g(t)\alpha_{Rt}(Q_\psi)\,dt,\qquad
                        V_R(s)=e^{i s Q_R(g)} .
$$
这里的时间窗仍有固定物理宽度。$Q$ 在格步能量二以上作零延拓。

## 结论

对每个预定 $s_0<\infty$，可在不改变给定内盒的情形下选择一个固定的紧支外窗 $\chi$，使对每个 $N$ 有
$$
 \boxed{\quad
    \sup_{\substack{|s|\le s_0\\|t|\le c/8}}
     \left\|
        \left(V_R(s)\alpha_{Rt}(A_\zeta)V_R(s)^*
                            -e^{i q s}\alpha_{Rt}(A_\zeta)\right)
                                          P_{\lambda/4}
     \right\|
          \le C_{N,q} R^{-N}\|A\| .
             \quad}                                                 \tag{1}
$$
内盒的尺寸与 $\nabla\chi$ 的距离满足前页要求，$c$ 只须依赖一个固定下界距离。外窗可在较大但固定的半径内。若已给 $\chi$，则 (1) 对其允许的一个固定正角度段成立。也可以对 $\chi=0$ 的远区乘子取右侧旋转因子一。远区中每一小盒均须保持所说的距离比例。特别，对实物理时间的固定紧支光滑卷积，可以把 $A_\zeta$ 换成 $A$ 后在该卷积下使用，因为 $1-\zeta$ 只读离零固定正距离的能量差，误差为任意幂。

此处比较实际内区作用；未声称 $V_R(s)$ 在全空间算子范数下支于小盒，也未由 (1) 得到其在任何真空表示中必有连续极限。$\chi$ 与格距无关，但允许随 $s_0$ 改变。

## 角速度算子的能量变化

令
$$
              D_\chi^2=\sum_{x,i}|\chi_{x+e_i}-\chi_x|^2 .
$$
则对[式 (1) 的荷](discrete.md#结论与谱约定)，
$$
                        \|[H,Q]\|\le C D_\chi .                     \tag{2}
$$
先给空间乘子 $C_\chi=\sum b_e j_e$ 证明
$\|T C_\chi T\|\le C(\sum b_e^2)^{1/2}$，其中 $b_e$ 是任意有限实系数，仅在同一层的切向键上。将其二范数归一为一，按[板的幂次](../insertion/slab.md#格点板的范数)交替排列，固定格距时每份板恰可取两步宽。各复制品的边集互离。对无源净流 $I$，任意实系数 $a$ 有
$$
          \log\mathbb E e^{\sum_e a_e I_e}
               \le b_R\sum_e(\cosh a_e-1).
$$
直接用复偏移后的余弦作用取模，$\cos(\nabla\theta)\le1$ 即得。各板独立选正负号时，因 $|b_e|\le1$，指数矩至多 $e^{C l}$，$l$ 为板数。故净流各板绝对值八次幂乘积期望至多 $C^l$。在两端固定外词时照前引证明以两次反射去掉外荷，舍去头尾板的数目可随支撑而变，取幂次根后无影响。得到所需范数，再在能量 $[0,2]$ 上撤一格时间，得 $\|P_2 C_\chi P_2\|\le C D_\chi$。

由[离散守恒 (5)](discrete.md#当层的精确恒等式)，$[H,Q]$ 是 $P_2 C_\chi P_2$ 乘
$i\omega\coth(\omega/2)/2$，$\omega$ 为左能量减右能量。此函数在 $[-2,2]$ 光滑，作紧支延拓后其 Fourier 核可积。乘法等于对时间共轭作该核的积分，证明 (2)。在可能的对角上利用 $C_\chi$ 本身含两端 $e^H$ 的差即可。仅有 $Q$ 的粗范数 $O_\chi(R^2)$ 不能给 (2)。

## 时间平滑与能量传播

写 $D=D_\chi$。从 (2) 得 $\|[H,Q_R(g)]\|\le C_g D$。为把酉群的能量泄漏估到任意幂精度，用一个固定实偶光滑函数 $\xi$，支于 $[-1,1]$，在零附近为一，取 $M=\sqrt R$，另记
$$
                         Q'= \xi(M\operatorname{ad}_H) Q_R(g).
$$
$Q'$ 自伴，仍只作用于 $P_2$，且 $\|Q'-Q_R(g)\|\le C_{N,\chi}R^{-N}$。事实上乘子为
$(\xi(M\omega)-1)\psi(\omega)\int g(t)e^{i Rt\omega}dt$，在 $|\omega|\ge c/M$ 上任意固定阶导数为任意幂小，故 Fourier 核的一范数亦然。乘 $O_\chi(R^2)$ 足够。

在 $P_2$ 上用 $e^{M H}$ 共轭，记 $Q''=e^{M H}Q'e^{-M H}$。有
$$
           \|Q''-Q'\|\le C_g M D .
$$
确实该差是 $[H,Q_R(g)]$ 乘 $M h(M\omega)$，$h(z)=(e^z-1)\xi(z)/z$ 为固定光滑紧支函数，仍用 Fourier 核的一范数。由自伴的 $Q'$ 及有界扰动，对 $0\le E<E+\Delta<2$，
$$
          \|(1-P_{E+\Delta}) e^{i s Q'} P_E\|
               \le \exp[-M(\Delta-C_g |s|D)] .                     \tag{3}
$$
只须在 $P_2$ 上计算，外侧没有耦合。用 Duhamel 换回 $V_R(s)$ 只多任意幂误差。

## 二维截断和有限旋转

固定足够大的物理半径 $B$，使给定的小方块在内部并有足够余隙。可取
$$
         \chi(x)=\eta\!\left(\frac{\log(|x|/B)}{\log L}\right),
$$
$\eta$ 光滑，$(-\infty,0]$ 上为一，$[1,\infty)$ 上为零，原点取一。则
$$
            D_\chi^2\longrightarrow\int_{\mathbb R^2}|\nabla\chi|^2
                 =\frac{2\pi}{\log L}\int_0^1|\eta'(r)|^2\,dr.
$$
由[空间分离的逐键证明](discrete.md#在整层撤去外能量)，$c,\lambda$ 可以在选 $L$ 以前用最小分离距离固定。每一键按真实距离使用相同比例的估计盒，最终逐键求和常数允许依赖 $L$。选 $L$ 充分大，使 $C_g s_0 D_\chi<\lambda/8$。于是对 $|s|\le s_0$，
$$
                \|(1-P_{\lambda/2})V_R(-s)P_{\lambda/4}\|
                                              \le C_N R^{-N}.
$$
按[单端交换子 (3)](discrete.md#结论与谱约定)，$[Q_R(g),\alpha_{Rt}(A_\zeta)]-q\alpha_{Rt}(A_\zeta)$ 在 $P_{\lambda/2}$ 的输入上是任意幂小。其全空间粗界为 $O_{\chi,q}(R^2)\|A\|$，足以消去上述尾部。对
$e^{-iqs}V_R(s)\alpha_{Rt}(A_\zeta)V_R(s)^*P_{\lambda/4}$
求导积分即得 (1)。
