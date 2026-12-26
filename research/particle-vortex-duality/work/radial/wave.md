# 由局部旋转控制一段 Casimir 余弦变换

**条件推导，待复核。** 沿用[局部荷的精确矩关系](casimir.md)。本页不对 $Q\Omega$ 或磁对向量的 Casimir 谱尾加条件。额外使用的是 $Q$ 所在的**原磁双锥**，例如取[楔内截断荷的共形推前](collar.md)。结论给出一个有限能带检验。

设 $Q$ 从属于 $M(O_R)$，$b=(Q-\langle Q\rangle)\Omega$ 有限范数，$O_R=\{|t|+|\mathbf x|<R\}$。取互相类空的两个小双锥及其中一对实磁窗 $f,g$，$a=a(f,g)$，$G=G(f,g)\ne0$。要求对 $|t|<d$，$Q(t)=e^{\mathrm i tH}Qe^{-\mathrm i tH}$ 在第一锥实现单位转角，在第二锥作用平凡。若在 $O_r$ 实现转角，$r<R$，可取任意 $0<d<r$，第一锥紧含于 $O_{r-d}$，第二锥在 $O_{R+d}$ 的类空补中。

令 $v=P_2 b$，$A=\sqrt{\mathsf C}$ 在磁对空间。记
$$
          c_s=\frac1{\sqrt2}\log\frac{2s-R}{R},\qquad
          u_* = \sup_{s>R} \frac{d\,c_s}{2s+d}.
$$
则 $u_*>0$，且
$$
              \boxed{\quad 2\Im\langle \cos(u A)v,a\rangle=G
                                 \qquad (|u|<u_*).\quad}             \tag{1}
$$
得到区间而非仅在零处的所有阶导数。此处还不能把区间直接换成整轴。

## 一个有限带检验

给定 $0<u<u_*$，$\gamma>0$，有
$$
      \|\mathbf1_{[0,\gamma)}(A)a\|
          \ \ge\ \frac{|G|}{2\|v\|}-\frac{\|a\|}{\cosh(u\gamma)} .
 \tag{2}
$$
$\|v\|$ 可用 $\|b\|$ 代替。故若右端严格为正，则反对称两磁腿可见一份初级谱
$$
             \lambda(\lambda-3)+l(l+1)<\gamma^2,
                      \qquad l\ge1,\qquad \lambda\ge l+1 .
$$
特别地，若磁对的非零 Casimir 谱均在 $[\gamma^2,\infty)$，就有 $B_J>0$。有限带判别只看磁初级的有界维数及自旋，不要求预先控制无穷多高能投影。此处未在实际模型估计足够的间隙或校准 $\|b\|$ 与所选窗的数值。

**由 (1) 证明。** 令 $Y(u)=2\Im\langle \cos(uA)v,a\rangle$。把余弦中 $A$ 改为 $\sqrt{A^2-\gamma^2}$，在负数处按双曲余弦理解。所得 $Y_\gamma$ 在 $0<u<u_*$ 等于 $G\cosh(\gamma u)$。确实对每个实 $z\ge0$，
$$
 \cos(u\sqrt{z^2-\gamma^2})
  =\cos(uz)+
   \sum_{n\ge1}\frac{2\gamma^{2n}}{4^n n!(n-1)!}
      \int_0^u u(u^2-t^2)^{n-1}\cos(tz)\,dt .
$$
可对右端展开余弦并逐项作 Beta 积分。$z^{2j}\gamma^{2n}$ 项为
$(-1)^j\binom{n+j}{n}u^{2n+2j}/(2n+2j)!$，即左式系数。对实 $z$ 各积分取绝对值后用 $z=0$ 的正级数支配，故可以通过任意有限谱配对。代 (1) 就是 $z=0$ 的等式乘 $G$。按 $A<\gamma$ 与 $A\ge\gamma$ 分开，左侧谱乘子模分别至多 $\cosh(\gamma u)$ 与一，得到 (2)。

## 正能量和根 Casimir 的联合谱

由自伴谱截断，$b$ 属于 $E(O_R)=\overline{M(O_R)_{\rm sa}\Omega}$。把 $O_R$ 伸缩为 $O_{R/s}$，按[四分之一转动 (1)](quarter.md#结论)有
$$
       \|((2s-R)/R)^D C e^{-H} S_{1/s}b\|\le \|b\|.
$$
$C$ 表半空间换球的酉，$S_{1/s}$ 表磁伸缩。$P_2$ 化约所有这些实群作用，球中取相应两磁腿投影。由[带内分解](casimir.md#非负算子和零空间)，在初级上
$$
       0\le\mathsf C\le D(D-3)+(D-1)D\le 2D^2 ,
$$
在后裔上左端能值不变而 $D$ 升高。由谱投影交织，$A$ 与伸缩、时间能量的谱均交换。故
$$
                       \|e^{c_s A-sH}v\|\le\|b\|.                   \tag{3}
$$
这里只使用 $v$ 来自一枚**真正磁代数**内的算子，未对一般磁对偶网中的额外场作 (3)。

## 用时间小窗估计 Taylor 余项

对任意非负整数 $j$ 及 $|t|<d$，[精确矩 (4)](casimir.md#一串精确矩)给
$$
             2\Im\langle e^{\mathrm itH}v,A^{2j}a\rangle
                                         =\mathbf1_{j=0}G .
$$
固定 $s>R$、$0<d'<d$ 及 $\kappa>s/c_s$。取偶数 $n$，将 $t$ 按概率密度
$$
           h_n(t)=\frac{b_n}{d'}(1-t^2/(d')^2)^n_+,\qquad
                           b_n\le C\sqrt n
$$
平均。这里正部施于括号再取幂。其 $n$ 阶分布导数的一阶范数至多 $C\sqrt n\, (2/d')^n n!$。确实在 $[-1,1]$ 上用 Legendre 多项式的 Rodrigues 公式和 $|P_n|\le1$，端点在这一步还没有点质量。后一界亦可从
$P_n(x)=\pi^{-1}\int_0^\pi (x+\mathrm i\sqrt{1-x^2}\cos\theta)^n\,d\theta$
直接得到。于是 $|E^n\widehat h_n(E)|$ 有同一上界，且 $\widehat h_n(E)\to1$ 对每个固定 $E$ 成立。

令 $\nu$ 为 $v,a$ 间的联合复谱测度，变量为 $A$ 的 $z\ge0$ 及 $H$ 的 $E\ge0$。余弦展开到次数 $n-1$，按上面的精确矩，平均后只剩 $G$。余项绝对值至多
$$
                \frac{2|u|^n}{n!}\int z^n |\widehat h_n(E)|\,d|\nu|.
$$
在 $z\le\kappa E$ 用导数界，代价至多
$C\sqrt n(2\kappa |u|/d')^n\|v\|\|a\|$。在 $z>\kappa E$，(3) 给
$$
          \int_{z>\kappa E} e^{(c_s-s/\kappa)z}\,d|\nu|
                                           \le\|b\|\|a\| .
$$
在这个区域用 $|\widehat h_n|\le1$ 及 $z^n/n!\le(c_s-s/\kappa)^{-n} e^{(c_s-s/\kappa)z}$，所以第二部分代价至多 $2(|u|/(c_s-s/\kappa))^n\|b\|\|a\|$。

取 $\kappa=(s+d'/2)/c_s$，两项同时趋零的充分条件为 $|u|<d' c_s/(2s+d')$。平均后的余弦配对本身由 $|\widehat h_n|\le1$ 和逐点收敛趋于 (1) 左端。最后令 $d'\uparrow d$ 并对 $s$ 取上确界即得 (1)。时间窗随展开阶数改变，因而无需一枚固定的实紧支窗有指数 Fourier 下降。
