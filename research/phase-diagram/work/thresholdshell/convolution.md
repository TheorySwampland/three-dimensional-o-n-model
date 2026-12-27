# 单条格边与纵向自旋的动量卷积

研究推导，待复核。沿用[短频带](short.md)的三维有序模型，$h=R^{-2}$，$\partial=h\partial_h$ 保持格频率不动，$q$ 为一枚纵向波的格频率，$p=Rq$。取居中单键 $U_{v,0}$，
$$
   G_h(q)=\sum_x e^{\mathrm i q\cdot x}
                      \operatorname{Cov}_h(U_{v,0},T_x),\quad
   C_h(q)=h Q_T(q),\quad D=N-1,\quad
   e_0=\partial_\beta m/3,\quad d_\alpha=d_{v\alpha}.
$$
下面的积分 $\int_k$ 取 $\mathbb R^3$ 及 $d^3k/(2\pi)^3$，记
$$
   t_k=\frac{m}{m+\rho |k|^2},\qquad I=\int_k t_k^2=\frac{\lambda^{3/2}}{8\pi},
                       \qquad \lambda=m/\rho .
$$

## 结论

有 $\delta,\eta>0$，在 $|p|\le R^\delta$ 一致有
$$
 \boxed{\begin{aligned}
  C_h(q)&=\frac{D}{2R}\int_k t_k t_{k+p}+O(R^{-1-\eta}),\\
  m\partial G_h(q)&=
      \frac{D}{2R}\int_k\left[
         e_0(t_k^2+t_k t_{k+p}-2t_k^2 t_{k+p})
                 -2\sum_\alpha d_\alpha k_\alpha(k_\alpha+p_\alpha)
                                                    t_k^2 t_{k+p}
                        \right]+O(R^{-1-\eta}).
 \end{aligned}}                                                     \tag{1}
$$
在 $p$ 有界时，余项对缩放频率取任意预定有限阶导数仍有严格幂改进。这里 $G_h$ 本身含一份有非零极限的局部量，故先对场求导。

## 两种迹

使用[均值长度的平方恒等式 (5)](../thermal/packet.md#第一轮场微分)，取 $l$ 为不超过 $R^{1-\gamma}$ 的最大二次幂，$\gamma>0$ 充分小。记 $B_2$ 为 $B=\sum_x |a_x|^2/(2V)$ 对两枚纵波 $q,-q$ 的场导数。另取
$$
                       P(q)=h^{-1}(\mathcal V E_v(q))_1.
$$
在 $B_2$ 中，短频带的总和用[一枚短频带 (1)](short.md#结论)第二项，在 $P(q)$ 中用同式第一项。两处均至多为 $C_\epsilon l R^{-2+\epsilon}$。留下的量分别为
$$
        -(\mu_H H_l^\circ/V)_2,\qquad
                    -\big[V^{-1}\kappa_H(U_v(q),H_l^\circ)\big]_1 .
$$
第二式用[单能量方向微分](../thermal/motion.md#单位长度给出的微分)，$U_v(q)$ 表示未除体积的相位和。两份中心化单腿的乘积与能量取协方差，恰是三阶累积量，这在实际变化的场中也成立。故与[平滑迹](../thermal/correction.md#只留连续变分式的迹)同样，两项各为 $-1/(2R)$ 乘下述积分，均带 $W_l(k/R)$ 并在基本盒放大 $R$ 倍后积分。

* 第一项的被积函数为按内轴 $\xi$ 求和的真实 $C_4$，四个缩放动量和方向为 $(p,T),(-p,T),(k,\xi),(-k,\xi)$。$C_4$ 是 $h^3$ 倍每点四阶源累积量。
* 第二项的被积函数为 $h^{-1}(E_v(q))_3$，三枚波为 $(p,T),(k,\xi),(-k,\xi)$，也对 $\xi$ 求和。这里 $h^{-1}$ 来自单键响应代替压强。单枚场微分带 $h$，将两枚额外单腿也读成场微分需除 $h^2$，积分变元另付 $R^{-3}$，故前因子同上。

先取 $\gamma$ 小于[局部能量 (1)](directional.md#结论)允许的频率幂及 $1/8$，局部能量的误差损失可先取 $1/8$。再取短频带中的 $\epsilon<\gamma/4$，最后取外部 $\delta$ 小于短频带允许的幂及 $\gamma/2$。因 $|k|\lesssim R^\gamma$，第一项可用[变分系数扩大到较大频率 (3)](../thermal/correction.md#一条频率较大的腿)，第二项用局部能量公式。替换后含前因子的误差至多 $C R^{-2+1/8+3\gamma}$。

## 计算两种变分系数

在纵场 $e(1+\psi)$ 上，单位解为 $e$。一枚横向场 $Y f$ 的解的一阶横向分量 $u_f$ 满足
$$
                   (-\rho\Delta+m(1+\psi))u_f=m f .
$$
两枚纵向附加腿的变分二次响应均为零。取两枚同轴横向腿 $f,g$，动量为 $k,-k$。压强的二阶系数为 $m$ 乘 $f u_g$ 的平均。对 $\psi$ 再作用两枚相反纵波，按两个顺序微分逆算子。第二个顺序作 $k\mapsto-k$，两项合计在积分内给 $2m t_k^2 t_{k+p}$。

对局部能量，两枚横向腿给
$$
       e_0\big(fu_g+g u_f-(1+\psi)u_fu_g\big)
                -\sum_\alpha d_\alpha\partial_\alpha u_f\partial_\alpha u_g .
$$
对 $\psi$ 再作用一枚纵波时，$u_f$ 的系数从 $t_k$ 变成 $-t_{k+p}t_k$，相位改为 $k+p$。合并两种顺序得
$$
     -e_0[t_k^2+2t_k(1-t_k)t_{k+p}]
                +2\sum_\alpha d_\alpha k_\alpha(k_\alpha+p_\alpha)
                                                  t_k^2 t_{k+p}.
$$
以上两种被积函数在 $|k|\ge 2(1+|p|)$ 都为 $O(|k|^{-4})$，故去掉 $W_l$ 的误差至多 $C R^{-1-\gamma}$。于是对某个 $0<\eta<1$，
$$
 \begin{aligned}
    B_2&=-\frac{Dm}R\int_k t_k^2 t_{k+p}+O(R^{-1-\eta}),\\
    P(q)&=\frac{D}{2R}\int_k
       \left[e_0(t_k^2+2 t_k(1-t_k)t_{k+p})
          -2\sum_\alpha d_\alpha k_\alpha(k_\alpha+p_\alpha)t_k^2 t_{k+p}
       \right]+O(R^{-1-\eta}).
 \end{aligned}                                                       \tag{2}
$$

## 接回真实谱

由[变场系数 (4)](../thermal/texture.md#场波系数满足的方程)及[单键方向微分 (1)](../thermal/motion.md#单位长度给出的微分)，
$$
       B_2=M(\partial-1)C_h(q)+C_h(q)^2,\qquad
       P(q)=M\partial G_h(q)+C_h(q)G_h(q).
$$
写 $t^h_k=mh/(mh+\rho |k|^2)$。第一行候选 $C_*=\frac{D}{2h}\int_k t^h_k t^h_{k+q}$ 满足
$$
                    (\partial-1)C_*=-\frac D R\int_k t_k^2t_{k+p},
$$
因为 $\partial t^h=t^h(1-t^h)$。用[全频率纵向界 (3)](symbol.md#沿固定频率变场)的 $C_h=O_\epsilon(R^{-1+\epsilon})$ 和 $M=m+O(R^{-1})$，实际与候选的差在 $\partial-1$ 下为 $O(R^{-1-\eta})$，可缩小 $\eta$。从固定大半径起，保持 $q$ 不动，传播因子 $(r/R)^2$，故第一行成立。第二式用[单腿 (6)](symbol.md#两个初值尺度)及半步相位，$G_h(q)=e_0+O_\epsilon(R^{-1+\delta+\epsilon})$。由 (2) 得 (1) 第二行。固定阶频率导数由[相对位置插值](../thermal/motion.md#体量与插值规则)得到，先缩小 $\eta$ 即可。
