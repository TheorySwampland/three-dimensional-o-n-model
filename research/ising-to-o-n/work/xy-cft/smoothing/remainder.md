# 以法向流二点余量限制贯穿

**条件定理，研究推导待复核。** 在[一片零场角流](wall.md)的非零全格距极限、标准柱曲率界之外，再假定磁场共形和[磁应力系数](../stress/diagonal.md#模板和四磁腿量) $B>0$。实际只用下述单流的可见性和径向有限能带秩。没有假定真实角流完全属于磁空间。

## 两种二点余量

取任意共同聚列，其余量按**分离点**计算。第一轴记为时间，流为 $j_{x,1}=\beta_\chi\sin(\theta_{x+e_1}-\theta_x)$。以 $r$ 为格距倒数，原格磁腿除以 $a_r$，流乘 $r^2$。由[单流的磁投影](../screen/visible.md)，在任意多个互离磁点前，一枚真实流等价于径向磁空间中的极向量 $v$。这是能量二的守恒初级，内部变换为行列式。用 $\mathscr S$ 表共同聚点，记
$$
 \begin{aligned}
   N_{\mathscr S}(t)&=-\mathscr S(j_1(0)j_1(t e_1)),\\
   d_{\mathscr S}(t)&=t^4 N_{\mathscr S}(t)-\|v_1\|_{\rm rad}^2,\\
   \delta&=\sup_{\mathscr S} d_{\mathscr S}(1),\\
   \delta_2&=\limsup_{n\to\infty}
      [-n^4 E(j_{0,1}j_{ne_1,1})]-(16\pi^2 B_J)^{-1}.
 \end{aligned}                                                       \tag{1}
$$
$B_J$ 是[反对称双磁模板的四点读数](../../ising-iii/internal.md#自旋一的下界与双磁模板)。则 $0\le d_{\mathscr S}(t)\le\delta\le\delta_2<\infty$。特别 $\delta_2$ 不要求掌握全部磁多项式。若 $\delta=0$，一片角流检验的任意固定幂次都成立。

确实，共同正时间平面空间内的磁词闭包等距于磁场的平面空间。取正时间 $a$，按反射方向，真实法向流和径向磁初级的平面投影满足
$$
      \operatorname{proj}_{\rm mag}[j_1(a e_1)]
                    =[v_1(a e_1)],\qquad
      \|(1-\operatorname{proj}_{\rm mag})[j_1(a e_1)]\|^2
                  =(2a)^{-4}d_{\mathscr S}(2a).
                                                                    \tag{2}
$$
第一式在全部互离点词上检验即可。[点核极限](../channel/mixed.md)及[共同反射正性](../screen/rotation.md)给左侧，右侧由[小球至半空间的嵌入](../stress/radial.md#两个任意径向态的分离配对)定义。法向在镜面下反号，故两点式均按负号取值。第二式给非负性。用 $[tr]$ 取代 $r$ 作格距倒数，这次重标下 $v$ 不变，因磁腿正则变化，$v$ 恰有维数二，故 $d_{\mathscr S}(t)\le\delta$。最后用[单流 Ward 定标](../screen/visible.md#磁径向投影)及 Cauchy，$\|v_1\|^2\ge(16\pi^2 B_J)^{-1}$。有界性来自[角流四次上界](volume.md)。

## 结论

对 $t>0$ 取 $w=t\mathbf1_{Q_{6R}\setminus Q_{2R}}/(R^3 a_R)$。沿用[两端设置](wall.md#读数)，记
$$
       \mathcal T(t)=\limsup_{R\to\infty}\sup_{u,v}
                                  u^{\mathsf T}K_{u+v+w}v .
$$
此处端权 $v$ 与上节的投影向量分开使用。则对每个 $0<\zeta<1$ 有
$$
      \boxed{\quad
      \mathcal T(t)\le C_\zeta
         \left[N^{-1+\zeta}+N^2\sqrt{\delta}\right],
           \qquad t\ge 2 N^{3-\Delta},\quad N\ge1 .
      \quad}                                                         \tag{3}
$$
特别对每个 $0<\gamma<1/6$，
$$
                \inf_t\mathcal T(t)\le C_\gamma\delta^\gamma.
$$
因而从两点取得[三荷检验](../wall.md#两个不同半径的递推)的固定正门槛，只需 $\delta$ 充分小。$\delta=0$ 则对每个 $0<\zeta<1$ 有 $\mathcal T(t)\lesssim_\zeta t^{-(1-\zeta)/(3-\Delta)}$。以上都可把 $\delta$ 放大到 $\delta_2$。尚未从原格证明这些余量足够小。

## 把有限能带一次配准

任取整数 $q>2$。先在一份固定的共同聚点中计算。用[单片](wall.md#读数)的 $p,b$ 记
$$
               V=\int p'(x_1)b(x_2)b(x_3)v_1(x)\,dx .
$$
这在半径 $A$ 的磁径向空间中定义，固定 $A\ge8$。积分内的点与球面有固定余量，其向量范数由半径一小球嵌入控制，位置连续，故 $\|V\|_{\rm rad}\le C\|v_1\|_{\rm rad}$。

按[径向能级计数](../stress/volume.md)，$E_{D}([0,q))$ 有有限秩。限制到分别对两个内部坐标反号都为奇的子空间。内球中由互离光滑磁窗乘积给出的径向向量线性包稠密。事实上可先用互离内点词，再由反射范数的连续性抹平，各窗之间仍有正间隙。用两个反号作群投影，只留各颜色腿数皆奇的项。于是可选固定有限张这样的多项式，使它们的有限能带投影恰为一组基。按此基线性组合成 $P(V)$，有
$$
       E_D([0,q))([P(V)]-V)=0,\qquad
       \|[P(V)]-V\|_{\rm rad}\le C_q,\qquad
        \text{组合系数模}\le C_q .                                 \tag{4}
$$
基和常数只用共同的磁场理论与真实流上界。对于平面 $x_1=z$，$z\ge8A$，先扩球至半径 $z/2$，再嵌入半空间，故该差的反射范数至多 $C_q z^{-q}$。实际单片与 $V$ 在这个平面的余量则由 (2) 积分，至多 $C\sqrt{\delta}\,z^{-2}$。后者的常数与 $q$ 无关。

说明如何在所有格距上选取同一套有限模板。可取固定有限组位于测试点以外的互离磁点词，使单流的分离配对决定全部可能的 $v_1$。确实所有候选都在同一个有限维初级层，球反演后的外词稠密，所以一组有限线性泛函即可分离，均可取实。将格点单流与这些词的配对代入固定线性左逆，得到向量 $v_1^{(r)}$。在每份共同收敛子列上它趋于相应的 $v_1$，在全列一致有界。用其代替 (4) 中的 $v_1$，每个磁窗用 $1/(r^3a_r)$ 乘原格点和，便得一份符合单片检验格式的 $P_r$。在 $h/r\to z$ 时，$t_h(J_r-P_r)^2$ 展开的三类项，只用互离点的联合核，各个积分在分离紧集上收敛。因为每份子列可再取共同聚点，得到
$$
    \limsup_{\substack{r\to\infty\\ h/r\to z}}
          t_h(J_r-P_r)
          \le C_q z^{-q}+C\sqrt{\delta}\,z^{-2},
                                    \qquad z\ge8A.                  \tag{5}
$$

## 传回空带

在[六臂任意幂比较](../screen/crossbox.md#任意幂的传递)中取幂 $q$，于是[空带误差 (6)](wall.md#单镜余量的用途)改为
$$
             C_q(M^{-q}+\sqrt\delta\,M^{-2}).
$$
同样求和并补回中间全部场，得到
$$
       \mathcal T(t)\le C_q\left[
              N^{-1}M^{2-2\Delta}+N^2 M^{2-q}
                                  +N^2\sqrt{\delta}\right]
                         \qquad(t\ge2N^{3-\Delta}).
$$
对 $N$ 充分大取 $M=\lceil N^{\zeta/(2-2\Delta)}\rceil$，再选择使次项至多为 $N^{-1}$ 的固定 $q$ 即得 (3)。有限多个 $N$ 用两端曲率上界。对 $0<\delta<1$ 取 $N$ 可比于 $\delta^{-1/(6-2\zeta)}$ 得指数 $(1-\zeta)/(6-2\zeta)$，$\zeta$ 可任意小。
