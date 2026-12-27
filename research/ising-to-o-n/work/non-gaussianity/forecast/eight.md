# 一根有号窗给出的八倍检验

**研究推导，待复核。** 本页是[四个磁势的能量例子](energy.md#四个磁势)的必要后果。允许使用一般回归磁核，不限精确幂。它给出一个可用于全部分量的充分排除条件。这个条件尚未由球面图推出。

## 结论

取[双向回归](../onset/recurrent.md#读两端增长)的三维正 Yukawa 混合 $G$，$\beta\in(1,2]$，允许牛顿核，$K=G^{-1}$ 取在全空间，$\mathcal E$ 为相应能量。固定非负非零光滑紧支窗 $h$。按
$$
        H=G h,\quad F=G f,\qquad
       A(ff;hh)=\mathcal E(F^2,H^2),\qquad
              S(f,f;h,h)=\mathcal E(F H,F H)
$$
定义两种四阶配对。则有一列**实光滑紧支有号窗** $f$ 使
$$
 \boxed{\qquad
    \frac{A(ff;hh)}{S(f,f;h,h)}\le -8+o(1),\qquad
      \frac{S(f,h;f,h)}{S(f,f;h,h)}\le -7/2+o(1).
         \qquad}                                                    \tag{1}
$$
所以在真实的四阶极限上，如果能证明对每个实 $f$ 有 $A(ff;hh)\ge-c S(f,f;h,h)$，常数 $c<8$，就可排除这个候选和它的一切正倍数。这个检验也区分[非负输入上的牛顿例子](sign.md#牛顿核)。后者通过了非负窗上的异轴符号检验。

## 全空间的能量

记 $p(r)=\int_{B_r}G$，则
$$
     \widehat G(\xi)=L(|\xi|^2),\quad
        L(t)=\int_{[0,\infty)}\frac{\mu(ds)}{t+s},
         \qquad L(r^{-2})\asymp p(r),
$$
见[磁谱单位](projection.md#频率平均)。这里 $p(\infty)=\infty$。故 $K$ 的符号有表示
$$
     \frac1{L(t)}= a t+\int_{(0,\infty)}
                                   \frac{t}{t+s}\,\nu(ds),
            \qquad a\ge0,\qquad \nu\ge0.                             \tag{2}
$$
确实有限原子时相邻两极之间有唯一简单零点，倒数在该处的留数为负，长除法的线性系数为正。在 $t=0$ 处取值得到另外的非负常数项。一般正混合用有限原子近似使 $L(t)$ 在 $t>0$ 逐点收敛，将所得测度除以 $1+s$，把常数项和线性项分别放在零和无穷远。总质量由 $t=1$ 时的值控制，取弱极限即可，核 $(1+s)t/(t+s)$ 在两端连续。由于 $L(0+)=\infty$，最后常数项为零。

逐项反演，得到
$$
 \begin{aligned}
    J(x)&=\int_{(0,\infty)}
             \frac{s e^{-\sqrt{s}|x|}}{4\pi|x|}\,\nu(ds),\\
    \mathcal E(v,v)&=a\int|\nabla v|^2+
                   \tfrac12\iint(v_x-v_y)^2 J(x-y)\,dx\,dy ,\\
   a r^{-2}+\int \min(1,|x|^2/r^2)J(x)\,dx
                           &\asymp 1/p(r).
 \end{aligned}                                                       \tag{3}
$$
末式对每个质量作 $u=\sqrt{s}|x|$ 的缩放，所得积分与 $(1+s r^2)^{-1}$ 可比。对下文的 $\mathcal E(Gg,V)=\int gV$，可从光滑紧支 $V$ 起用 Fourier 变换验证，$\mathcal E(Gg,Gg)=G(g,g)$。固定紧支光滑 $g$ 的势有界，因而它的平方也有有限能量，仅用乘积差分分配到两个因子即可。

## 环带与平方差

次序取定后不妨 $h$ 支在 $B_1$。选择 $0\le\chi\le1$ 光滑，支在 $2<|x|<2R$，在 $4\le |x|\le R$ 上为一。内外过渡带分别取固定形状和以 $R$ 缩放的固定形状。先考虑磁势
$$
                  F=\frac{\chi}{\sqrt H},\qquad v=F H=\chi\sqrt H.
$$
$H$ 在紧集上有正底，且光滑。用 $K H=h$ 和支撑互离，按 (3) 的乘积公式有
$$
 \begin{aligned}
   -\mathcal E(F^2,H^2)
      &=\int\frac{\chi(x)^2}{H(x)}
              \left(2a|\nabla H(x)|^2+
                  \int(H(x)-H(y))^2 J(x-y)\,dy\right)\,dx\\
      &\ge 8 B,\\
   B&=a\int\chi^2|\nabla\sqrt H|^2+
          \tfrac12\iint\min(\chi(x),\chi(y))^2
                       (\sqrt{H(x)}-\sqrt{H(y)})^2 J(x-y)\,dx\,dy .
 \end{aligned}                                                       \tag{4}
$$
第一行也可直接在 $\mathcal E(H,2 F^2 H)=0$ 中展开。双积分先把两点对称化，再用
$$
       (u^{-1}+w^{-1})(\sqrt u+\sqrt w)^2\ge8\qquad(u,w>0).
$$
这给出了与梯度部分相同的常数。

另一方面对 $0<\epsilon\le1$，
$$
                \mathcal E(v,v)\le (1+\epsilon)B+C/\epsilon .         \tag{5}
$$
确实在一对点的差分中先取较小的 $\chi$ 乘 $\sqrt H$ 的差，其余用 $\chi$ 的差乘其中一份 $\sqrt H$。所需的截断费用受固定倍下式上控，
$$
        a\int H|\nabla\chi|^2
           +\int H(x)\int|\chi(x)-\chi(y)|^2 J(x-y)\,dy\,dx .
$$
把内、外截断各付一次，设当前截断半径为 $s$，为 $1$ 或 $R$。在 $B_{4s}$ 中按 Lipschitz 常数 $C/s$ 及 (3)，费用至多
$C\int_{B_{4s}}H/p(s)\lesssim1$。在盒外，只有 $y\in B_{2s}$ 起作用。用 $H(x)\lesssim p(s)/s^3$，再按 (3) 积 $|x-y|\ge 2s$ 的尾部，仍有常数界。这证明了 (5)。


## 能量发散与紧支逼近

有 $\mathcal E(v,v)\gtrsim\log R$。事实上[读两端增长](../onset/recurrent.md#读两端增长)得到正密度的二进位移 $j$，在这些位移处取 $t=2^j$ 有 $G(t)\asymp p(t)/t^3$。其中 $p(t)$ 的上界只须向内的同一可积幂。取 $8\le t\le R/4$ 并稀疏至相邻倍率至少八，仍有 $c\log R$ 个。取
$$
     w_t=(t^3p(t))^{-1/2}\mathbf1_{\{t/2<|x|<3t/4\}}.
$$
支撑上 $H\gtrsim G(t)$，故 $\langle v,w_t\rangle\gtrsim1$。而 $G(w_t,w_t)\lesssim1$，对 $s\le t/8$ 有
$$
  G(w_s,w_t)\lesssim
      \sqrt{\frac{s^3}{p(s)}\frac{t^3}{p(t)}}\,\frac{p(t)}{t^3}
                       \le \sqrt{s/t}.
$$
末步由 $rG(r)$ 不增，$p(t)/p(s)\le(t/s)^2$。故 $G(\sum w_t,\sum w_t)\lesssim\log R$。对 $\langle v,\sum w_t\rangle$ 用能量 Cauchy 即得所需下界。取 $\epsilon=(\log R)^{-1/2}$，代入 (4) 和 (5) 得到 (1) 的第一式。第二式由 $2S(f,h;f,h)=A(ff;hh)+S(f,f;h,h)$。

最后说明这样的 $F$ 确能由紧支窗逼近。固定 $R$，取 $f=K F$。由 (3) 写成补偿二阶差分，
$$
     f(x)=-a\Delta F(x)+
           \tfrac12\int(2F(x)-F(x+y)-F(x-y))J(y)\,dy.
$$
这在 $L^1$ 和一致范数下都绝对可积，只须分别用二阶导数及零阶的界。对每阶导数同样成立，故 $f$ 光滑，在无穷远一致趋零。$Gf$ 与 $F$ 在非零频率相同，由 Fourier 变换作用于避开零的测试即可知。两者都在无穷远趋零，所以差多项式为零。将 $f$ 用大球光滑截断，剩余 $g$ 的 $L^1$ 和一致范数都趋零。因 $G$ 局部可积并在远处有界，$Gg$ 一致趋零，能量也趋零，由 $G(g,g)$ 的绝对积分界即可，或再截断并用下半连续性。平方和乘积也在能量中收敛，仍只用一阶差分。因此对每个 $R$ 分别取充分大的截断就得到所述紧支窗。

## 局部平方不可积时

若允许非负窗 $h$ 也随序列变动，且 $G\notin L^2_{\rm loc}$，则上面的两个比值还可以都趋于 $-\infty$。取 $h$ 为原点处逼近点质量的非负光滑概率密度，固定 $F$ 非零、光滑且紧支于 $1<|x|<2$。此时 (2) 的 $\nu$ 非零，否则是牛顿核。故 $K(F^2)$ 在原点邻域严格为负且有负的统一上界，在 $F$ 的支撑外非正。由 $H\to G$ 在穿孔空间局部光滑收敛和 Fatou 引理，
$$
       \int H^2 K(F^2)\longrightarrow-\infty,\qquad
                         \mathcal E(FH,FH)=O(1).
$$
第一式等于 $A(ff;hh)$，可直接按 (3) 展开配对。对每一份 $h$ 再作前段的紧支逼近。特别对于 $G(x)=c|x|^{\beta-3}$，$1<\beta\le3/2$ 均适用。
