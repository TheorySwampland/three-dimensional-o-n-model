# 一根真热键测试就能消去任意小单态模板的主项

**原格研究推导，待复核。** 用[本原单位](unit.md#逐聚点结论) $p_n$ 及[完整物理热层](crossing.md#整个物理空间中的第一单态)。此处给出[对偶项目 T43 中热键版本](../../../../particle-vortex-duality/work/crossover/floor.md#任意单态模板的向外比较)的逐聚点消元步骤。关键是对可变支撑、可变上确界的模板也要检验其完整原格预测。没有把该模板先验投到磁空间。

## 墙范数和远测试

$F$ 为支在 $Q_{r/2}$ 的有界实读数，$r\ge 2$，内部 $O(2)$ 不变且全格中心化。允许 $F,r$ 同时变化。记
$$
    m_k(F)=E_{Q_{4k}}^{\rm free}
                           |E[F\mid\partial Q_k]|,\qquad
    \ell_n(F)=\frac{\mathbb E[F U_{e_1}(20n e_2)]}{p_{20n}^2}.
$$
$n\ge r$ 取充分大整数，故 $p_{20n}$ 为实际两键单位，$\ell_n(U)=1$。取 $\alpha>0$ 严格小于[Te1](crossing.md#整个物理空间中的第一单态)的共同余量，并令 $d_0+\alpha<3$。用带起点 $r$ 的量
$$
                 N_n(F)=\max_{r\le k\le n}
                       (k/n)^\alpha\,m_k(F)/p_k .
$$
起点在同一次消元中不变。则有
$$
       |\ell_n(F)|\le C m_n(F)/p_n,\qquad
                         N_n(U)\le C.                              \tag{1}
$$
事实上两槽各投到半宽 $n$ 的真壁，再切出两份四倍自由盒即可，用[本原单位 (3)–(5)](unit.md#全轴相对幂)。此外 $m_l(F)\le C m_k(F)$ 对 $l\ge k\ge r$ 成立，见[单镜传递 (11) 后的外向比较](../screen/crossbox.md#任意幂的传递)。

## 统一消去

有 $\omega(u)\downarrow0$，使
$$
       \boxed{\quad
          \ell_n(F)=0\quad\Longrightarrow\quad
          \sup_{n\le k\le2n}m_k(F)/p_k
                                 \le \omega(n/r)\,N_n(F).
             \quad}                                                \tag{2}
$$
$N_n(F)=0$ 时直接由 (1) 及外向比较成立。若 (2) 失败，沿 $n/r\to\infty$ 的一列反例取 $Y_n\to Q$。记
$$
             Z_n=F/(p_n N_n(F)),\qquad V_n=U/p_n .
$$
对于每个固定 $0<u\le1$，由[固定倍率极限](unit.md#逐聚点结论)，有
$$
       \limsup m_{\lfloor un\rfloor}(Z_n)\le u^{-e(Q)-\alpha},
       \qquad
       \limsup m_{\lfloor un\rfloor}(V_n)\le C u^{-e(Q)} .
                                                                    \tag{3}
$$
指数使用当前聚点的 $e(Q)$，不是全轴最大的维数。尤其允许不同聚点的低带位置相差超过某份单独谱隙。

以 $e_2$ 为物理时间轴，在同一个原格超滤中使用[完整物理空间的原格径向展开 (2)](../pairball/radial.md#结论)及[单次真面的纯化 (2)](../pairball/purify.md#结论)。对两列中的任一列 $W_n$，每个小固定半径 $\rho$ 都有一根向量 $x_\rho(W)$，满足
$$
 \begin{aligned}
   \|x_\rho(W)\|&\le C \rho^{-e(Q)-\alpha},\\
   x_R(W)&=(\rho/R)^{D_{\rm p}}x_\rho(W)
                                          &&(R\ge \rho),\\
   \psi_t(W)&=L_{2t}e^{-C_{\rm p}}(\rho/t)^{D_{\rm p}}x_\rho(W)
                                          &&(t\ge\rho).
 \end{aligned}                                                     \tag{4}
$$
$\psi_t$ 是向时间负侧移动 $\lfloor tn\rfloor$ 格再对零面作预测的真反射向量；$C_{\rm p}$ 是物理时间能量的反演像，$L_{2t}$ 是长度乘 $2t$ 的酉。具体取原展开中的支撑半宽为 $\rho/B$，$B$ 固定充分大，由 (3) 得第一式；真正模板的物理支撑趋零。不同起点的展开在共同大半径相同，因为 $\psi_t$ 确定且各热步单射。故可在一列 $\rho\downarrow0$ 上同时使用 (4)，无需改变超滤或嵌入。

对 $R=1$ 固定，截在能量 $\ge E>e(Q)+\alpha$ 处，第二式和第一式给范数上盖 $C\rho^{E-e(Q)-\alpha}$，故高带为零。两列都内部不变且中心化。真面预测保留这两个条件，在 (4) 中由热步单射及真空不动把条件传回 $x_\rho$。内部群在物理空间保持真空及盘，故与相应热步对易。于是[完整物理谱隙 (1)](crossing.md#整个物理空间中的第一单态)给
$$
                   x_1(Z),x_1(V)\in\mathbb C\varepsilon_Q .
$$
这里即使有低于三的非磁物理荷，也不能在这个带内贡献。

在 $t=10$，两向量的内积是 $\lim_{\mathscr U}\mathbb E[Z_n U_{e_1}(20ne_2)/p_n]=0$，由零面分隔、$U$ 平行于镜面及消元条件。又 $\|\psi_{10}(V)\|=\lim p_{20n}/p_n=20^{-e(Q)}>0$。由 (4) 在同一直线上的单射，$x_1(Z)=0$，再由第二式反向得各个 $x_\rho(Z)=0$。因此 $Z_n$ 在每个固定小正镜距的整面反射范数都趋零。

用[单镜到整壳 (1)](../screen/crossbox.md)，由 (3) 得 $m_n(Z_n)\to0$。该处若用普通子列，可先对趋零的一列固定二进镜距对角取子列，其余镜距靠热步收缩，壳上界由外向比较即可。于是
$\sup_{n\le k\le2n}m_k(F)/(p_k N_n(F))\to0$，与反例矛盾，得 (2)。

本证明只用了完整径向展开和真镜转移来消去余项，未用[旧单盒分箱的不可见消失](../../../../particle-vortex-duality/work/crossover/scale.md#不可见时的消失)。它处理的是无其他对称假设的一切内部单态，并不要求 $F$ 是固定热键的乘积。
