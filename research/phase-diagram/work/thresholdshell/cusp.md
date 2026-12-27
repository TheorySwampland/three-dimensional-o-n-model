# 零场单键与远处纵向自旋的首项

研究推导，待复核。三维最近邻铁磁单位球面，任意固定有限 $N\ge2$，$\beta$ 在有序集内的紧区间 $J$。沿纵轴 $T$ 选向的零场纯态记为 $\nu_T$。记 $m=m_*(\beta)$，$\rho$ 为体刚度，$\lambda=m/\rho$，$\kappa=\sqrt\lambda$。单键 $E_v=s_0\cdot s_{\mathbf e_v}$。方向系数 $d_\alpha=d_{v\alpha}$ 见[单键局部能量 (2)](directional.md#结论)，$e_0=(\partial_\beta m)/3$。

## 结论

有 $\sigma>0$，在格点 $x$、$r=|x|\to\infty$ 时一致有
$$
 \boxed{\quad
      \operatorname{Cov}_{\nu_T}(E_v,T_x)
         =\frac{(N-1)m}{32\pi^2\rho^2}
                 \sum_{\alpha=1}^3 d_{v\alpha}\frac{x_\alpha^2}{r^6}
                                       +O(r^{-4-\sigma}).
       \quad}                                                       \tag{1}
$$
特别三向求和得到
$$
 \boxed{\quad
       \lim_{r\to\infty} r^4
             \operatorname{Cov}_{\nu_T}\Big(\sum_{v=1}^3 E_v,T_x\Big)
                    =\frac{(N-1)m}{32\pi^2\rho^2}\,\partial_\beta\rho .
        \quad}                                                      \tag{2}
$$
不要求 $x$ 沿格轴。例如三向首项为零时，结论给严格更快的衰减。在正场 $h=R^{-2}$、$r/R$ 处于固定正紧区间时还有
$$
 \begin{aligned}
  \operatorname{Cov}_h(E_v,T_x)
     =\frac{(N-1)m}{32\pi^2\rho^2}
        e^{-2\kappa r/R}
          \left[\frac{h e_0}{r^2}
                 +(1+\kappa r/R)^2\sum_\alpha d_\alpha\frac{x_\alpha^2}{r^6}
          \right]+O(R^{-4-\sigma}).
 \end{aligned}                                                      \tag{3}
$$
这里在有序内部取极限，未给出端点附近一致的误差。

## 减掉零动量

先用居中单键 $U_{v,0}=(s_0\cdot s_{\mathbf e_v}+s_0\cdot s_{-\mathbf e_v})/2$，取[动量卷积](convolution.md)的 $G_h(q)$。在连续坐标 $x\in\mathbb R^3$ 取
$$
 L_h(x)=\frac{\lambda e^{-\sqrt{\lambda h}|x|}}{4\pi |x|},
 \qquad
 \mathcal P_h(x)=\frac{N-1}{2m}
         \left[h e_0 L_h(x)^2+
                     \sum_\alpha d_\alpha(\partial_\alpha L_h(x))^2\right].
$$
写
$$
          \mathcal C_h(q)=
              \int_{\mathbb R^3}(\cos(q\cdot x)-1)\mathcal P_h(x)\,dx .
$$
因二阶消失，这个积分在 $h\ge0$ 时绝对收敛。$\mathcal C_0$ 为一次齐次，且在单位球上光滑。具体地，径向积分给常数乘 $\int_{S^2}|q\cdot u|\sum_\alpha d_\alpha u_\alpha^2\,du$，在局部转动坐标中只需对多项式系数微分。

令 $\partial=h\partial_h$，保持未缩放频率 $q$ 不动。按[动量卷积 (1)](convolution.md#结论)，存在 $\delta,\eta>0$，使 $R|q|\le R^\delta$ 时
$$
         \partial\big(G_h(q)-G_h(0)-\mathcal C_h(q)\big)
                                      =O(R^{-1-\eta}).               \tag{4}
$$
核对连续式。用该页的 $t^h_k$，$\widehat L_h(k)=t^h_k/h$，故 $\partial\widehat L_h=-t^h_k\widehat L_h$。质量项的 $\partial$ 给
$$
              h^{-1}\int_k(t^h_k t^h_{k+q}-2(t^h_k)^2t^h_{k+q}).
$$
梯度平方的 $\partial$ 给
$$
          -2h^{-2}\int_k k_\alpha(k_\alpha+q_\alpha)
                                      (t^h_k)^2t^h_{k+q}.
$$
两项都再减去自身的零频率值。对梯度项应先微分再作 Fourier 卷积。$\partial_\alpha L_h$ 在零点为 $O(|x|^{-2})$，$\partial\partial_\alpha L_h$ 在零点附近有界，正场时二者都在无穷远指数衰减。可先将前者作热核平滑，再用其 $L^1$ 收敛及后者的有界性，频率侧用显示的可积乘积支配。令 $k=K/R$ 后恰是该页第二行扣掉零动量的结果，其中不依赖 $q$ 的 $e_0\int_K t_K^2$ 相消。

由于同时反演与相对频率插值，(4) 在 $R|q|\le1$ 时右侧可加因子 $(R|q|)^2$，允许预先缩小 $\eta\in(0,1)$。从充分大的固定 $R_0$ 积到 $R$。起点差为 $O(|q|^2)$。对 $s\le\min(R,1/|q|)$ 积分至多
$C |q|^2\int_{R_0}^{\min(R,1/|q|)}s^{1-\eta}\,ds/s$，余段至多 $C|q|^{1+\eta}$。因此再缩小 $\delta$ 有
$$
    G_h(q)-G_h(0)=\mathcal C_h(q)+O(R^{-1-\eta_1})
                          \qquad(R|q|\le R^\delta),                 \tag{5}
$$
其中 $\eta_1>0$。

## 零场的尖点

由[单腿全频率公式 (5)](symbol.md#沿固定频率变场)，$G_h-G_0$ 的一致范数为 $O_\epsilon(R^{-1+\epsilon})$。从真实边到居中边只乘有界相位平均。$G_0$ 为实际零场 Fourier 和，由[零场绝对求和](absolute.md#两端的绝对估计)识别。另有
$$
                        \|\mathcal C_h-\mathcal C_0\|_\infty\le C/R .
$$
确实质量项的 $L^1$ 范数为 $O(\sqrt h)$，梯度项作差后至多 $C r^{-4}\min(1,h r^2)$，同样可积至 $O(\sqrt h)$。固定 $q\ne0$ 小，取 $R=|q|^{-1-\delta/2}$，仍在 (5) 内，于是存在 $\eta_2>0$ 使
$$
         G_0(q)=G_0(0)+\mathcal C_0(q)+O(|q|^{1+\eta_2}).
                                                                    \tag{6}
$$
实际正向键的变换在原点附近等于居中式乘
$e^{\mathrm i q_v/2}/\cos(q_v/2)$。在 (5)、(6) 加回这份乘子时，常数项多出一项线性多项式，其余误差仍有严格幂改进。这里用 $|\mathcal C_h(q)|\lesssim|q|+1/R$，可再缩小 $\delta,\eta_1,\eta_2$。不在远离零频率处作除法。

## 从尖点取回格点

给出 (6) 的反演细节。取光滑紧支截断 $\chi$，在零频附近为一且支在基本盒内部。$\chi\mathcal C_0$ 的连续逆变换在 $|x|=r\to\infty$ 时为 $\mathcal P_0(x)+O_A(r^{-A})$，$A$ 可任取。确实 $\mathcal C_0$ 以温和分布反演时在原点外恰为 $\mathcal P_0$，由对称地减常数可直接与测试函数配对。删去高频尾按二进环带分部积分，次数 $j$ 的导数在频率 $b$ 处为 $O_j(b^{1-j})$，因此每档至多 $C_j b^4(rb)^{-j}$。截断后的常数及一次项同样有任意幂尾。

在所取格点用[三个方向的高阶平均](../thermal/mixed.md#从谱回到局部交矩)，宽度 $s=\lfloor r^{1-\theta}\rfloor$，$0<\theta$ 足够小。实空间的去平均误差可取 $O(r^{-8})$，连续主项也可这样处理，因为它的 $j$ 阶导数在所用邻域是 $O_j(r^{-4-j})$。平均的 Fourier 乘子至多 $C_a(1+s|q|)^{-a}$，故 (6) 中的误差在平均后至多为 $C s^{-4-\eta_2}$，固定远频部分用有界性。先选 $\theta$ 小再选足够高阶，证明 (1)。由[三向系数和](directional.md#结论)即得 (2)。

对 (5) 用 $s=\lfloor R^{1-\theta}\rfloor$，$0<\theta<\min(\delta/2,\eta_1/6)$。低频误差至多 $C R^{-1-\eta_1}s^{-3}$。高频格谱用全频率有界性，连续主项可在 $R|q|\ge R^\delta/2$ 逐档分部积分。具体地有 $\mathcal C_h(q)=R^{-1}\mathcal C_1(Rq)$，在 $|p|\ge1$ 时 $|\nabla^j\mathcal C_1(p)|\lesssim_j |p|^{1-j}$。对 $j=0,1$ 在 $|x|=|p|^{-1}$ 分开，小球用余弦差和正弦各自的消失，外侧按倍增环带对振荡部分分部，常数部分只需积分 $O(|x|^{-4})$。$j\ge2$ 时小球直接积分 $|x|^{j-4}$，大球同法分部。故高频尾在任一平均平移后仍小于任给负幂。由 $\mathcal P_h(x)$ 的明确式即得 (3)。

## 退序的必要符号

在任一有序分支上，定义
$$
       A(\beta)=\lim_{n\to\infty}
           \frac{32\pi^2\rho}{(N-1)m}\,n^4
              \operatorname{Cov}_{\nu_T}
                \Big(\sum_v E_v,T_{n\mathbf e_1}\Big).
$$
则 $A=\partial_\beta\log\rho$。若有序分支有有限右端 $b$，由[刚度在零磁化处消失](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md)，对任一分支内 $a$ 必有
$\lim_{c\uparrow b}\int_a^c A(\beta)\,d\beta=-\infty$。故沿分支趋近 $b$ 必出现开温段，在每一内点三向能量与足够远的纵向自旋严格负相关，且归一化后的负部不可积。若能在所有这种边缘附近证明此归一化负部可积，即排除重入。本页没有假定零场的能量与纵向自旋有统一相关符号。
