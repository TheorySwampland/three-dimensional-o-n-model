# 一张热核图的球谐等于带升维余核的整数流和

研究推导，待复核。任一固定连通有限多重图，去自环，边上用 $S^{d-1}$ 的球面热核 $k_{t_e}^{(d)}$，$d\ge3$，$t_e>0$。热生成元为 $\Delta$，先验为概率。将要读出的次数 $n$ 允许任意大。置
$$
       \lambda_j=j(j+d-2),\qquad a=(d-2)/2,\qquad
       B_j=(a+1)_j/j!\asymp_d (1+j)^a .
$$
括号为上升阶乘。选不同端点 $x,y$，独立给各边选参考方向，$\partial$ 为有向散度，$b=\delta_x-\delta_y$。

## 精确求和

把单点自旋写成
$$
    s=(r e^{\mathrm i\theta},w),\qquad
        w\in\mathbb R^{d-2},\quad |w|\le1,\quad r=\sqrt{1-|w|^2}.
$$
球面先验给 $w$ 单位球内的均匀概率 $\nu_0$。记 $d\nu_j=B_j r^{2j}\,d\nu_0$。在维数 $d+2j$ 的球面上只看同样的 $d-2$ 个坐标，边缘恰为 $\nu_j$，记投影后的时间 $t$ 热核相对 $\nu_j$ 的密度为 $L_{j,t}(w,w')$。也就是在其余两组各 $2+2j$ 维的方向上独立均匀平均热核。

对 $\partial f=n b$ 的整数流，写
$$
       m_e=|f_e|,\qquad m_v=\tfrac12\left(n|b_v|+
                                 \sum_{e\ni v} m_e\right),\qquad
       \mathcal E(f)=\sum_e t_e\lambda_{m_e}.
$$
各 $m_v$ 为整数。以 $Z$ 记未插入球谐的整图配分，则
$$
 \boxed{\begin{aligned}
    Z h_n(x,y)&=\sum_{\partial f=n b}
          e^{-\mathcal E(f)}\,
          \frac{B_n \prod_e B_{m_e}}{\prod_v B_{m_v}}\ \Psi(f),\\
     \Psi(f)&=\int\prod_{e=ij} L_{m_e,t_e}(w_i,w_j)
                                          \prod_v d\nu_{m_v}(w_v).
 \end{aligned}}                                                     \tag{1}
$$
对时间一致离零的图族，$c_d^{|E|}\le\Psi(f)\le C_d^{|E|}$，常数也依赖所选的时间下界。特别，形状和时间下界固定时，$\Psi$ 的上下界不依赖 $n$。没有额外的流向相消项。

## 读单边的平面角次数

在一条边上有
$$
 k_t^{(d)}(s,s')=
     \sum_{l\in\mathbb Z} e^{\mathrm i l(\theta-\theta')}
              B_j e^{-t\lambda_j}(rr')^j L_{j,t}(w,w'),
                 \qquad j=|l|.                                     \tag{2}
$$
为证之，取 $l\ge0$，$z=r e^{\mathrm i\theta}$。直接用球面的生成元得
$$
 \Delta_{S^{d-1}}(z^l P(w))
    =z^l\left[\sum_{ij}(\delta_{ij}-w_iw_j)\partial_{ij}P
           -(d+2l-1)w\cdot\nabla P-\lambda_l P\right].
$$
方括号内前两项正是升维后投影坐标的生成元。在有限次数的多项式空间上取半群，再以 $d\nu_l/d\nu_0=B_l r^{2l}$ 换回原测度，得到 (2) 相应的 Fourier 系数。检验 $P$ 遍及全部多项式便足以确定它，在反号情形取共轭。

置 $p=d+2j$。升维后各次球谐维数不超过 $\binom{p+k-1}k$，所以
$$
    \|L_{j,t}-1\|_\infty
       \le\sum_{k\ge1}\binom{p+k-1}k e^{-t k(p-1)}
       =(1-e^{-t(p-1)})^{-p}-1 .                                    \tag{3}
$$
在 $t\ge t_0>0$ 时右端随 $j$ 至少指数趋零，余下有限个 $j$ 用正热核在整个球上的正下界及半群。故得到 $\Psi$ 的界，(2) 也绝对一致收敛。$L$ 在接近 $w=0$ 时的固定阶导数有仅依赖 $d,t_0$ 和阶数的界。确实取内积
$w\cdot w'+rr' u$，$|u|\le1$，对 $|w|\le1/2$ 求固定阶导数，用带状多项式在 $[-1,1]$ 上的 Markov 不等式只在 (3) 的各项多付次数的固定幂。

最后把插入的球谐按共同旋转写成 $B_n\bar z_x^n z_y^n$ 的期望，因为 $\nu_0 r^{2n}=1/B_n$。在各边取 (2)，各点的角积分恰要求所写散度。余下各点的 $r^{2m_v}$ 依次换成 $\nu_{m_v}/B_{m_v}$ 即得 (1)。$n=0$ 同样给 $Z$。
