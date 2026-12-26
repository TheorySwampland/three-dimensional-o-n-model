# 加权微分形式只需控制匹配热流的反向导数

**条件引理，研究推导待复核。** 处理[从过渡形式到局部标量势](../exit/form.md#局部微分形式估计)中的真实报告律。给任意 $n$ 个中心化实信号 $X=(X_i)$，无须独立，假设
$$
                    \sup_i \mathbb E e^{c X_i^2}\le C .
$$
统一归一的有限磁窗报告由[磁矩配对](../../os/field.md)满足此项。令 $\mu_t$ 为 $X+\sqrt t\,Z$ 的律，$Z$ 为标准高斯，独立于信号，$t\ge1$。所需估计在 $\mu=\mu_1$ 上。本页只增加一项沿匹配路径的有限矩条件，不要求对所有数据求最坏导数。尚未在三维 XY 得到该项。

## 条件与结论

记 $p_t$ 为 $\mu_t$ 的正密度，取
$$
       \frac d{dt}F_t(y)=-\frac12\nabla\log p_t(F_t(y)),\qquad
           F_1(y)=y,\qquad T=K n,\qquad G=F_T^{-1}.                  \tag{1}
$$
$K$ 为充分大的固定数。给定 $1<q<p<\infty$，固定 $1\le j\le4$。取 $K$ 只依赖于 $c,C,p,q$，记 $\delta=q^{-1}-p^{-1}$，$r=4/\delta$。假设
$$
             \boxed{\quad
       \left\|\|\textstyle\bigwedge^k DG\|_{\rm op}\right\|_{L^r(\mu_T)}
             \le C_0 n^A,\qquad k=j,j+1 .
             \quad}                                                \tag{2}
$$
$n<k$ 时相应外幂视为零。则对[光滑多项式增长类](../exit/form.md#局部微分形式估计)的任意 $j$ 形式 $\omega$，
$$
     \boxed{\quad
     \inf_{\eta\in\mathscr P^{j-1}}\|\omega-d\eta\|_{L^q(\mu)}
                 \le C_{p,q,j} C_0 n^{A+(j+1)/2}
                                                   \|d\omega\|_{L^p(\mu)} .
            \quad}                                                 \tag{3}
$$
而且对任意 $\tau>0$，右端加 $\tau$ 后可同时使
$$
          \|\eta\|_{L^q(\mu)}
                \le C_{p,q,j} C_0 n^{A+j/2}\|\omega\|_{L^p(\mu)}
                              +\tau .                              \tag{4}
$$
因此在四次下降中可直接选所需的四枚原函数，不必每次再求一次低阶逆。可以预先只取四组指数 $p,q$，由二开始至略低于二结束。另可直接从 $p>2$ 开始。

## 正向运动与后验

有 $\partial_t p_t=\tfrac12\Delta p_t$，恰为 (1) 的连续方程。记
$$
      C_t(y)=\operatorname{Cov}(X\mid X+\sqrt t Z=y).
$$
直接微分高斯密度得
$$
        -\tfrac12\nabla^2\log p_t(y)
                 =\frac1{2t}\operatorname{Id}-\frac{C_t(y)}{2t^2}.
                                                                    \tag{5}
$$
流在 $[1,T]$ 上双向存在并给光滑微分同胚。为此在给定 $y$ 的后验里用 Jensen 下界密度，得
$$
    \Pr(|X-y|>u\mid y)
       \le\min\left(1,\exp\frac{|y|^2+\mathbb E|X|^2-u^2}{2t}\right).
$$
故速度至多线性增长，固定紧集上所有导数有界。沿流微分密度乘雅可比即得 $(F_t)_*\mu=\mu_t$。由 (5) 有
$$
 \begin{split}
      \|DF_t(y)\|_{\rm op}&\le\sqrt t,\\
       \left\|\textstyle\bigwedge^k DG(F_T(y))\right\|_{\rm op}
          &\le T^{-k/2}\exp\left(\frac12\int_1^T
           \sum_{i=1}^k\lambda_i(C_t(F_t(y)))\,\frac{dt}{t^2}\right),
 \end{split}                                                       \tag{6}
$$
其中 $\lambda_i$ 从大到小排序。首式对任一切向量平方微分，次式对任意 $k$ 维体积的对数微分。其导数为速度导数在当前 $k$ 维平面上压缩的迹，用最大 $k$ 个协方差特征值给出下界，再取倒数。故 (2) 可由 (6) 中指数在真实路径上的 $r$ 阶矩得到。这里不必只用最大特征值乘 $k$；若直接有后验协方差算子范数 $\le C_*t$，则当然足够。

## 宽高斯和旋转同伦

记 $\nu=N(0,T\operatorname{Id})$。$f=d\mu_T/d\nu$ 满足
$$
      f(y)\ge e^{-\mathbb E|X|^2/(2T)},\qquad
        \int f^a\,d\nu\le
            \mathbb E\exp\left(\frac{a(a-1)}{2T}|X|^2\right),
                        \qquad a\ge1 .                             \tag{7}
$$
第一式用中心化和 Jensen，第二式先在高斯平移的混合上用凸性，再积分平移密度的幂。由 $\mathbb E e^{c|X|^2/n}\le C$，任一事先给定的有限 $a$ 均可取足够大的 $K$ 保证右端一致有界。下文只需 $a$ 由 $p,q$ 决定。

在 $\nu$ 上对正次数 $l$ 形式 $\zeta$，给独立的 $u\sim\nu$，令
$$
   z_\theta=\cos\theta\,z+\sin\theta\,u,\qquad
   v_\theta=-\sin\theta\,z+\cos\theta\,u,\qquad
   H_l\zeta(z)=-\int_0^{\pi/2}
       (\cos\theta)^{l-1}\mathbb E_u[\iota_{v_\theta}\zeta(z_\theta)]\,d\theta .
$$
$\iota$ 是第一槽收缩。微分形式沿 $(\theta,z)\mapsto z_\theta$ 拉回，积分 $d\theta$ 方向，终点映射为常值，故
$$
            \zeta=d H_l\zeta+H_{l+1}d\zeta .
$$
对所有 $1<h<\infty$ 有
$$
           \|H_l\zeta\|_{L^h(\nu)}
                                 \le C_{h,l}\sqrt T \|\zeta\|_{L^h(\nu)}.
                                                                    \tag{8}
$$
确实在 $\nu\otimes\nu$ 下 $z_\theta,v_\theta$ 为两个独立的同律高斯。对固定 $\zeta(z_\theta)$，收缩的二阶矩为 $Tl|\zeta(z_\theta)|^2$，因为每个外积系数恰可从 $l$ 个坐标收缩得到。其余有限阶按高斯矩比较即可，对 $\theta$ 用三角不等式。这里不付环境维数的平方根。先对紧支光滑形式证明。若 $\zeta,d\zeta$ 均在 $L^h(\nu)$，先乘大球截断再局部磨光，用 (8) 即以分布意义保留同一恒等式。

## 拉回

取 $h$ 满足 $1/h=1/p+\delta/4$。置 $\zeta=G^*\omega$，则 $d\zeta=G^*d\omega$。由 (2)、(7) 的下界和 Hölder，
$$
   \|\zeta\|_{L^h(\nu)}\le C C_0 n^A\|\omega\|_{L^p(\mu)},\qquad
   \|d\zeta\|_{L^h(\nu)}\le C C_0 n^A\|d\omega\|_{L^p(\mu)}.
$$
再用 (8)，以及
$$
    \|U\|_{L^q(\mu_T)}
          \le\|f\|_{L^{h/(h-q)}(\nu)}^{1/q}\|U\|_{L^h(\nu)}
$$
换回宽报告。最后作 $F_T^*$，由 (6) 首式，$l$ 形式只付 $T^{l/2}$。于是
$$
      \eta=F_T^*H_j\zeta,\qquad
      \omega-d\eta=F_T^*H_{j+1}d\zeta
$$
分别满足 (4) 与 (3) 的界。它们给出 $\eta,d\eta$ 的 $L^q(\mu)$ 控制；以大球截断再磨光，在此图范数中逼近至任意精度即可，因 $\mu$ 在每个紧集有正的光滑密度。逼近形式紧支光滑，属于所需的 $\mathscr P^{j-1}$。

## 只对给定的形式作加权检验

还可不取 (2) 的整个范数。对给定 $\omega$，只要对 $\beta=\omega,d\omega$ 分别有
$$
                   \|G^*\beta\|_{L^h(\mu_T)}
                         \le C_0 n^A\|\beta\|_{L^p(\mu)}
$$
或给出右侧的直接上界，证明的最后一步完全相同。这里的检验只作用在实际外积的方向上。反向导数的最坏方向可能与所选形式无关。

单个固定方向的后验界本身很弱。对每个确定的单位向量 $v$，有
$$
     \mathbb E_{\mu_t}
            \exp\!\left(c_1\langle v,C_t(y)v\rangle/t\right)
                       \le (1-2c_1)^{-1/2},\qquad 0<c_1<1/2 .
$$
因为左侧二次型除以 $t$ 后至多为给定 $y$ 时 $\langle v,Z\rangle^2$ 的条件均值。该式没有控制依测量值选取的最大特征方向，也未给出同一路径上跨不同噪声强度的指数矩。
