# 从确定格点出发的横向路有多级磁窗损失

三维自由 XY 在 $\beta_\chi$ 有[非零全格距磁极限](../normalization.md)。采用[实际横向路](../arm/path.md)的定义，但指定一枚**确定的根格点** $y$，另端为固定 $x\ne y$。以下为研究推导，待复核。

## 结论

设 $s_j=s_0L^j$，$s_0$ 为足够大的整数，$L$ 为足够大的固定整数，$0\le j<k$，要求 $s_{k-1}\le |x-y|_\infty$。写 $Q_j=Q_{s_j}(y)$，$f_j$ 为各窗的均匀概率，$a_s^2=G_\infty(0,se_1)$。在自由有限耗尽图的零场中，用 $G$ 表当前图的单分量二点；对开路留下的逐点振幅 $p$，记
$$
                Z_j(p)=
         \big[G(f_j,f_j)-G_p(f_j,f_j)\big]/a_{s_j}^2 .
$$
有固定 $c,C>0$，使得
$$
 \boxed{\qquad
    \limsup_{\rm box}
       \frac{\mu_{xy,0}\{\#\{j:Z_j(p)\ge c\}<ck\}}{G(x,y)}
                           \le C e^{-c k}.
 \qquad}                                                          \tag{1}
$$
常数与两端位置、起始尺度和层数无关。可对任意非负权的远端求和。这里先固定有限个窗和端点，送自由盒增大。还得到对于每个 $1<q'<2\Delta$，当 $s_0\asymp |x-y|_\infty^\epsilon$、$s_{k-1}$ 与端距同阶时，除上述幂小例外外，至少有 $ck$ 个 $j$ 满足
$$
      \sum_{z\in\operatorname{range}\gamma}
                    \big(1+|z-y|_\infty/s_j\big)^{-2q'}
                            \ge c' a_{s_j}^{-2}.                   \tag{2}
$$

## 每次向前移动一个小窗

固定 $\lambda>0$ 充分小，置
$$
       w=\lambda\sum_{j<k} f_j/a_{s_j}.
$$
先在全格自由穷竭下证明
$$
                  K_w(x,y)\le
                      C(1-c_0\lambda^2)^k G_\infty(x,y).           \tag{3}
$$
与[单点周围一次加场](reflection.md)不同，需要在每次反射后保留全部未来的大尺度场。为此先处理最小尺度，每次移动远少于当层窗宽。

取 $y=0$、$x=(d,x_2,x_3)$、$0\le x_2,x_3\le d$、$d\ge s_{k-1}$。令 $l_j=\lfloor s_j/200\rfloor$，
$$
     D_j=[5l_j,6l_j)\times[l_j,2l_j)^2\cap\mathbb Z^3,
                 \qquad D_{-1}=\{0\}.
$$
在第 $j$ 步把根从 $v\in D_{j-1}$ 移至**任意** $u\in D_j$。记 $u-v=(a,b,c)$，则 $b,c>0$、$a>b+c$。在以 $v$ 为原点的坐标中，用
$$
                 z_1+z_2=b,\quad z_1+z_3=b+c,\quad
                                    z_1=(a+b+c)/2
$$
这三个反射，移动点依次到达 $(b,b,0),(b+c,b,c),(a,b,c)$。$x$ 始终在目标一侧，故可用[同侧比较 (3)](reflection.md#反射时删去非对称场)。每次先把当前场表和其反射取逐点最小。三个反射对全局原点的总位移至多 $s_j/4$。因 $L$ 足够大，直到第 $j$ 步末各步的此种位移之和至多 $s_j/2$。

形式地，把第 $j$ 步前的场取为
$$
       w^{(j)}
        =\lambda\sum_{m\ge j,\ m<k}
           \frac{f_m\mathbf1_{Q_{s_m-e_{j-1}}}}{a_{s_m}},
        \qquad e_j=\sum_{i\le j}\lceil s_i/4\rceil,\quad e_{-1}=0 .
$$
逐项取对称子场的和不会超过总场与其反射的最小值。故这三步后可在 $w^{(j+1)}$ 外共同保留 $\lambda f_j\mathbf1_{D_j}/a_{s_j}$，对所有移动点相同。这一项等于 $\lambda_j f_{D_j}/a_{l_j}$，$c_1\lambda\le\lambda_j\le C_1\lambda$，由体积比及正则变化。于是对每个 $v\in D_{j-1}$，
$$
         K_{w^{(j)}}(x,v)
          \le K_{w^{(j+1)}+\lambda_j f_{D_j}/a_{l_j}}(x,f_{D_j})
          \le (1-c_0\lambda^2)K_{w^{(j+1)}}(x,f_{D_j}).             \tag{4}
$$
第二步用[局部折扣](../arm/fold.md#转回响应)。其条件成立，因为未来各级源在 $D_j$ 引起的磁化至多
$C\lambda\sum_{m>j}a_{s_m}\le C'\lambda a_{l_j}$，由 Ward、零场行和与正则变化。折扣所用的全格体窗四阶亏损、振幅与四次迹条件同[随根细分](../arm/power.md#每个小窗上的输入)。

在 (4) 左端对上一窗根位置取均匀平均，连续使用 $k$ 次，最后 $G_\infty(x,f_{D_{k-1}})\le C G_\infty(x,y)$。这个常数只用一次，遂得 (3)。第一步直接取 $v=y$，未对初始根取平均。

## 转回一条真实路

在有限自由图上用[纵场改权](../arm/path.md#用多级场改变路径权)，给定原路及 $p$，有
$$
         \frac{d\mu_{xy,w}}{d\mu_{xy,0}}
          =\exp\big[-P(w)+P_p(w)\big],
$$
$P_p$ 为该图加场相对于零场的对数配分比。写 $V_j=G(f_j,f_j)/a_{s_j}^2\le C$。任取固定 $0<\Delta'<\Delta$，较大窗的行和给
$G(f_i,f_j)/(a_{s_i}a_{s_j})\le C L^{-\Delta'|i-j|}$。故
$$
 \begin{aligned}
          P(w)&\le\frac{\lambda^2}2\sum_j V_j+
                          C\lambda^2 k L^{-\Delta'},\\
          P_p(w)&\ge\sum_j\log\left(1+
                         \frac{\lambda^2}2 (V_j-Z_j(p))\right)
             \ge\frac{\lambda^2}2\sum_j(V_j-Z_j(p))-C k\lambda^4.
 \end{aligned}
$$
第一式用 Wick，第二式用同色 Ginibre 增压的超可加性。$\lambda$ 充分小后再取 $L$ 充分大，在 (3) 的比值下得到
$$
    \limsup_{\rm box}\frac1{G(x,y)}
       \int \exp\left[-\frac{\lambda^2}2\sum_{j<k}Z_j(p)\right]
                            d\mu_{xy,0}
                     \le C e^{-c_2\lambda^2 k}.
$$
$0\le Z_j\le C$，在损失层数过少的事件上指数有相应的下界，即得 (1)。按[命中上界 (2)](../arm/path.md#一个独立探针的命中与范围)，
$Z_j\le C a_{s_j}^{-2}\sum_{z\in\operatorname{range}\gamma}G(f_j,z)^2$，用二点正则变化给出 (2)。

## 原有纵场和有限盒

原有任意非负纵场时，实际开路测度 $\mu_{xy,h}\le\mu_{xy,0}$，按每条路径及同一余振幅 $p$ 比较。所以 (1) 的分子中可改用 $\mu_{xy,h}$，分母仍为原零场二点。若 $K_h(x,y)\ge c_3 G_\infty(x,y)$，也就控制了这份有场开路中的坏比例。

另设一张有限子图 $\Lambda$ 在 $Q_{D d}(y)$ 内齐全，$d=|x-y|_\infty$，$D$ 充分大，其余边可删弱。允许加任意非负场，$Z_j$ 中的 $G,G_p$ 都在 $\Lambda$ 撤场后计算。则
$$
      \mu^\Lambda_{xy,h}\{\#\{j:Z_j(p)\ge c\}<ck\}
              \le C (e^{-c k}+D^{-q'}) G_\infty(x,y).              \tag{5}
$$
先撤场。在全格自由耗尽图中，一条从 $y$ 到 $x$ 的路走出 $Q_{D d}$ 的质量至多 $C a_{\lfloor Dd\rfloor}^2$，由[小盒命中 (2)](../channel/landing.md#两种端点的命中界)在外沿取固定多个距离、尺寸均同阶于 $Dd$ 的小盒即可。这一估计对各窗中任意两点也成立，因为 $D$ 大。相对于耗尽图，留在齐全区域的同一条路和振幅 $p$ 的质量在 $\Lambda$ 只会增加，见[保留探针](../channel/landing.md#在有限柱内保留一份探针)。总零场质量只减。因此 $G^\Lambda(f_j,f_j)$ 的损失至多 $C a_{\lfloor Dd\rfloor}^2$，而 $G_p^\Lambda(f_j,f_j)$ 只减，故保留的路径上各个 $Z_j$ 至多减小 $C D^{-q'}$。把 (1) 的常数减半并取 $D$ 足够大，再用总质量之差，得到 (5)。

这仍然要求根和另一端在齐全部分的内部，或在全格以相应二点作比较。硬端之间的路径先穿越一个给定点后再取某段时，可能已经受到先前路径的削弱，不能不作比较就把该段当作这里的单点起始路。
