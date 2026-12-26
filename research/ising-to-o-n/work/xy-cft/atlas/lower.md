# 真实截锥在每个质量频率上的锐下界

**研究推导，待复核。** 取三维自由 XY 的 $\beta_\chi$ 及[非零全格距磁极限 W](../normalization.md)。用[整锥偏移律的识别](cone.md)及上半平面的 Schwarz–Pick 不等式，将[高倍频段的平均下界](../coboundary/mellin.md)提高到每个频率的点态下界。这里的截锥始终是全体内部局部磁词生成的真实截锥。

## 结论

沿用[质量导数乘子](../coboundary/parabola.md#结论) $b(\tau)$。它有取值于 $[0,1]$ 的实解析偶代表。设 $\gamma\in[0,\infty]$ 使[整过去锥的图正差](../coboundary/multiplier.md#结论)在每个一次向量 $\xi$ 上为 $\gamma\|\xi\|^2$。则
$$
                  \boxed{\qquad
                   \liminf_{|\tau|\to\infty}|\tau|\, b(\tau)
                                      =\frac{\gamma}{\pi}.
                        \qquad}                                     \tag{1}
$$
若 $\gamma=\infty$，左端为趋于无穷的通常极限。若 $\gamma<\infty$，对 $0<c<C<\infty$ 有
$$
           \lim_{T\to\infty}\int_c^C
                   \left|T b(Ts)-\frac{\gamma}{\pi s}\right|\,ds=0 .
                                                                    \tag{2}
$$
因此若非共形则某个 $c_*>0$ 使
$$
              \boxed{\quad b(\tau)\ge
                      \frac{c_*}{1+|\tau|}\qquad(\tau\in\mathbb R).\quad} \tag{3}
$$
等价地，截锥超额在一次空间中下控整份质量导数的对数质量坐标 $H^{-1/2}$ 范数平方，先乘相应的密度平方根并按[质量导数公式 (1)](../coboundary/parabola.md#结论)对横向动量和光向动量积分。由此任何一列高频上的 $o(1/|\tau|)$ 界都足以消去全部超额。没有证明这样的上界。

## 整锥图差就是偏移的一阶矩

以 $\mu$ 记[整过去锥的偏移概率](cone.md#结论)，$\rho$ 为有限偶测度。在标准部分有 $K=-D+W_-$，$D$ 为伸缩生成元。则
$$
           \gamma=
             \begin{cases}
              +\infty,&\mu(\{\infty\})>0,\\
              2\pi\int_{\mathbb R}\lambda\,d\mu(\lambda),
                                            &\mu(\{\infty\})=0 .
             \end{cases}                                           \tag{4}
$$
确实对 $D$ 的谱值 $d$ 和 $W_-$ 的有限谱值 $\lambda$，取[图正差积分](../equality/mean.md#两层正差)中两份第一槽的差，积分得
$$
      \int_0^\infty\left(\frac1{s+e^{2\pi(d-\lambda)}}-
                               \frac1{s+e^{2\pi d}}\right)ds
                         =2\pi\lambda .
$$
当 $\lambda=\infty$ 时第一项换成 $1/s$，积分给正无穷。按 $\mu$ 作平均时，负部分总量至多 $2\pi\int_{\lambda<0}|\lambda|\,d\mu$，由[详细平衡 (1)](cone.md#结论)有限，所以允许有号换序。最后用 $D,W_-$ 在一次向量中的联合谱为乘积即得 (4)。

## 从固定复角到高度一

对[内截锥的解析嵌入](edge.md#真截锥的解析向量) $u$，由[质量差 (6)–(7)](causal.md#质量差与零半径)，取真实半径时
$$
                        b(-t)=1-\|u(t+i)\|^2 .                      \tag{5}
$$
这给出实解析代表。它为偶，因为楔形模共轭使 $u(-\bar z)$ 为 $u(z)$ 的重数共轭，见[实结构](limit.md#不必选择子列)。

固定 $\epsilon>0$，令 $z=-T+i,\ w=-T+i\epsilon T$，$\epsilon T>1$。取标量全纯函数 $\langle v,u(\cdot)\rangle$，$v$ 为沿 $u(z)$ 的单位向量。若 $u(z)=0$ 以下不等式直接成立。由 Schwarz–Pick，
$$
         \frac{1-\|u(z)\|}{1+\|u(z)\|}
            \ge\frac1{\epsilon T}
                     \frac{1-\|u(w)\|}{1+\|u(w)\|}.
$$
事实上两点在同一竖线上，伪双曲距离为 $(\epsilon T-1)/(\epsilon T+1)$，而 $|\langle v,u(w)\rangle|\le\|u(w)\|$。由 (5)，将两侧用 $r\mapsto4r/(1+r)^2$ 在 $[0,1]$ 上的单调性换回平方缺口。令 $T\to\infty$，按[共同伸缩核 (7)](limit.md#不必选择子列)，得到
$$
         \liminf_{T\to\infty}T b(T)
             \ge \frac4\epsilon
                    \frac{1-\sqrt{m_\epsilon}}{1+\sqrt{m_\epsilon}},
       \qquad
       m_\epsilon=\int_{\mathbb R}
              e^{-2\arctan(\epsilon)\lambda}\,d\mu(\lambda).         \tag{6}
$$
具体地 $w=iT(\epsilon+i)$，在带上取 $\log(\epsilon+i)$，故平方范数的极限是
$\int e^{-2\arg(\epsilon+i)\lambda}d\rho(\lambda)$。用偶性及 $d\mu=e^{\pi\lambda}d\rho$ 即给所写的 $m_\epsilon$。

当 $\epsilon\downarrow0$，$m_\epsilon\to1-\mu(\{\infty\})$。若有非零复退化，(6) 右端趋于无穷。否则
$$
                \frac{1-m_\epsilon}{\epsilon}
                         \longrightarrow 2\int\lambda\,d\mu(\lambda).
$$
正半轴用单调收敛，负半轴由详细平衡给指数余量。因为
$4(1-\sqrt{m_\epsilon})/(1+\sqrt{m_\epsilon})
       =4(1-m_\epsilon)/(1+\sqrt{m_\epsilon})^2$，
由 (4) 得 (1) 的下界。

## 达到下极限

若 $\gamma$ 有限，用[原有的整档极限 (1)](../coboundary/mellin.md#结论)，
$$
            \int_c^C T b(Ts)\,ds
                         \longrightarrow\frac{\gamma}{\pi}\log(C/c).
$$
由已经证明的点态下极限，$T b(Ts)-\gamma/(\pi s)$ 的负部在该紧段一致趋零。积分极限再给正部趋零，得 (2)。这也排除了下极限严格较大，故有 (1)。

最后若磁场非共形，[整锥下界](../coboundary/multiplier.md#结论)给 $\gamma>0$。若 $b$ 在有限一点取零，(5) 将使解析收缩 $u$ 在内部取到单位范数。取该方向配对后最大模原理迫使它在整个上半平面为同一单位向量，矛盾。因此低频紧段也有严格正下界，证明 (3)。
