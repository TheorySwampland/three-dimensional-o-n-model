# 一张立方壳上只测三荷与二荷之差

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。设非零全格距磁极限 W、全部分离磁核共形、标准柱曲率有界 H 及[应力读数](stress/diagonal.md) $B>0$。记
$$
      h=\Delta,\quad y=D_2,\quad
      k_j(n)=E[z_0^j\bar z_{ne_1}^j],\quad
      b_n=\sqrt{k_2(n)},\qquad c_n=\sqrt{k_3(n)} .
$$
$L_3$ 为[磁径向荷三谱底](endpoint/gap.md)。只加下文一枚净荷一的壳读数检验，则
$$
 \boxed{\qquad k_3(n)\lesssim_\epsilon n^{-2L_3+\epsilon},\qquad
       \frac{c_n\sqrt{k_1(n)}}{b_n^2}\lesssim n^{-\delta},\qquad
              2h<y<3/2\qquad}                                     \tag{1}
$$
对每个 $\epsilon>0$ 和某个 $\delta>0$ 成立。无需匹配环或[单盒 (P)](entropy/grid.md)对全部测试成立。关键是把不可见的三荷先用近处一枚二荷降一层，所得次数低于二，可以使用[整壳的四臂尾](screen/low.md)。这里不会要求该次数低于三半。

## 壳读数

令 $\vartheta$ 为镜面 $x_1=n/2$ 的几何反射。$D=(-1/4,1/4)^3$，取 $D$ 内任一递增的磁窗有限分箱 $U_{n,j}$，按格距 $1/n$ 读，阈值避开极限原子。固定 $b=1/16$，对 $1\le l<bn/4$ 置
$$
      A_{n,l}=\frac{b_l^2}{b_n c_n} z_0^3\bar z_{l e_2}^2,\qquad
      P_{n,l}=E[A_{n,l}\mid\partial Q_{\lfloor bn\rfloor}],\qquad
      F_{n,l,M}=\frac{P_{n,l}}{\max(1,|P_{n,l}|/M)} .
$$
只用盒内 Gibbs 核便可求 $P_{n,l}$。$F$ 的内部荷为一。记 $F^\perp=F-E[F\mid U_{n,j}]$。要求对每个固定正整数 $M$，
$$
         \liminf_{j\to\infty}
         \limsup_{\lambda\downarrow0}\limsup_{n\to\infty}
                   E[F^\perp\,\vartheta\overline{F^\perp}]=0 ,
              \qquad l=\lfloor\lambda n\rfloor .                    \tag{2}
$$
$\lambda$ 只取二进即可。显然 (P) 足够，且只在荷一子空间用它，亦可把 $F$ 换成它的两个实分量分别检验。格点 (2) 尚待证明。

## 余下的一荷

由[三荷谱隙](endpoint/gap.md)和[二阶差上界](surface/determinant.md)，
$$
                  2y-h<L_3\le 2y-h+1<y+2 .
$$
若 (1) 首项失败，可取 $2y-h<p<L_3$ 和 $n\to\infty$ 的一列，使 $n^p c_n$ 刷新纪录，故
$$
             c_t/c_n\le (n/t)^p\qquad(1\le t\le n).
$$
可以取 $p<4$。依[三荷的可见能量上界](visitor.md)在该列的任一共同分离核极限，三荷 $T$ 对普通磁词不可见。固定一份这样的极限。按[多端分解](pole/factor.md)，$T$ 在混合矩中拆成真二荷 $Y$ 和一份独立的带荷核。其一对的因子写成
$$
              B_1(z)=|z|^{2y}\langle T(0)\bar T(z)\rangle,\qquad
           B_1(e_1)=1,\qquad B_1(z)\lesssim |z|^{-2a}
                   \quad(0<|z|\le1),\qquad a=p-y<2 .
$$
此处不用该因子在二点对角附近可积。单枚 $A_{n,l}$ 与任意远处磁点词的配对在固定 $\lambda$ 后趋零，包括固定分离紧集上的一致性。另一方面
$$
 \lim_{n\to\infty} E[A_{n,l}\,\vartheta\overline{A_{n,l}}]
   =\lambda^{4y}\langle Y(0)\bar Y(\lambda e_2)
                         \bar Y(e_1)Y(e_1+\lambda e_2)\rangle
       \longrightarrow1\qquad(\lambda\downarrow0).                \tag{3}
$$
最后一步由[分离二荷对回到真空](pole/random.md#分离小盒中的条件均值)的小盒条件化及删边比较。只用了其中的二荷结论，对 $a$ 没有三半的限制。

## 一阶预测的次数

使用[六条短方臂 (11)](screen/crossbox.md#任意幂的传递)的 $m_s,t_s$。先固定 $\lambda$，令 $l=\lfloor\lambda n\rfloor$。在初始半径 $4l$，按两枚端点各自半径 $l/8$ 的小盒分开条件化，得
$$
       \limsup_n m_{4l}(A_{n,l})
          \lesssim\limsup_n\frac{b_l^2}{b_n c_n}
                                 c_{\lfloor cl\rfloor} b_l
          \lesssim\lambda^{-a}.
$$
第一步用[前三荷边界上界](crown.md)和小比例下的纪录，第二步用二荷正规变化。

同样地，若反射面距原点 $s$，$8l\le s\le n/4$，由 (3) 的同一分解，在 $s/n\to u$ 的极限中
$$
                  \limsup_n t_s(A_{n,l})\le C u^{-a}.
$$
确实两处二荷对的四点在极限中至多 $C\lambda^{-4y}$，只需将四枚二荷各自放进半径 $\lambda/8$ 的盒。余下的 $B_1(2u e_1)$ 按纪录上界。每个固定 $\lambda$ 可对 $8\lambda\le u\le1/4$ 取一致界。用[六臂比较](screen/crossbox.md#任意幂的传递)的指数三、初始半径 $4l$，有
$$
            \limsup_n m_{\lfloor un\rfloor}(A_{n,l})\le C u^{-a}
                            \qquad(9\lambda\le u\le1/4).
$$
所以可让 $\lambda$ 沿一列充分慢地趋零，令 $A_n=A_{n,l}$，同时保留 (3)、与全部远磁词的零配对和每个固定小 $u$ 的上述预测界。只在可数个二进 $u$ 取对角线即够，间隙用 $m_s\le C m_t$ 于 $s\ge t$ 补上。

## 截断与一侧磁分箱

在上面的对角选择中可对每个固定 $j,M$ 同时保留 (2) 的内两层上极限作为上界。记当前 $P,F$ 为 $P_{n,l},F_{n,l,M}$。因 $a<2<\nu=4\gamma$，按[四臂尾 (3)](screen/low.md#一枚壳上的高水平)，对全格与半径 $4\lfloor bn\rfloor$ 的自由盒均有
$$
             \limsup_n E[|P|\mathbf1_{|P|>M}]
                                      \le C M^{1-\nu/a}.
$$
在两端各换成相应的 $P$，再用[分离盒相对于自由边缘的支配](stress/volume.md#一张切口的代价)，可将远端的 $P$ 换成 $F$。于是
$$
             \limsup_n\left|E[A_n\vartheta\bar F]-1\right|
                                      \le C M^{1-\nu/a}.           \tag{4}
$$
这里两个壳的内域互离。第一端只付自由盒的 $m_{\lfloor bn\rfloor}$，第二端用该自由盒的尾。

固定 $j,M$，有
$$
              E[A_n\vartheta\overline{E[F\mid U_{n,j}]}]\to0 .      \tag{5}
$$
这是[从分离核到外部磁分箱](screen/low.md#对完整原格测试恢复)中使用 (P) **之前**的结论。远处分离磁词的零值先给磁窗指数的一致可积配对，切四倍内盒和外部 Wick 界可去掉碰撞。再由预测的四臂尾去掉分箱边界，有限个系数均以 $M$ 为界。

由反射 Cauchy，
$$
 \left|E[A_n\vartheta\overline{F^\perp}]\right|^2
              \le E[A_n\vartheta\bar A_n]\,
                      E[F^\perp\vartheta\overline{F^\perp}].
$$
故 (3)–(5) 迫使 (2) 的左侧对充分大的 $M$ 至少为 $(1-C M^{1-\nu/a})^2$，矛盾。得到 (1) 首项。其余两项照[三荷谱隙及逐尺度卷积](third.md)得出。

实际上在 (2) 中只须使
$$
    \liminf_{M\to\infty}\liminf_{j\to\infty}
         \limsup_{\lambda\downarrow0}\limsup_{n\to\infty}
                           E[F^\perp\vartheta\overline{F^\perp}]<1 .
$$
这给一项严格数值门槛。
