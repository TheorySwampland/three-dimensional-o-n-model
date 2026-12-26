# 给定两份真空的全部合计表后保留绕数的逐点律

研究推导，待复核。用[绕数方差](variance.md)中已出现超对数亏量的同一低侧图。把两份真实真空的每一条键上的合计次数全部给出，仍可控制每个整数点上的条件绕数概率。对两个绕数一起指定时，只多一条确定的奇偶约束。估计在该处的单键平方改权后仍然成立。纵向周期的幂次可以在误差目标之后选取。

## 结论

沿用[方差图 (1)、(2)](variance.md#结论)的 $\beta_\chi<\beta<\beta_c$、$M=R^b$、$V=\mathbb E W^2$ 及实际接收键 $e$。记 $\mathbb P$ 为两份独立普通真空和共同编号的律，$k^\circ$ 为全部合计无向表，$\nu_e$ 为单键平方改权。置
$$
   \chi=\sum_{f\text{ 在切口}} k^\circ_f\bmod 2,\qquad
                 g(j)=\frac1{\sqrt{2\pi V}}e^{-j^2/(2V)} .
$$
给定表时，$W_1+W_2\equiv\chi\bmod 2$。记 $p_{ij}$ 为给定 $k^\circ$ 的 $(W_1,W_2)=(i,j)$ 概率，$p_i$ 为只指定 $W_1=i$ 的条件概率。因改权只依赖表，这两个函数在两种测度下相同。

任给固定 $L,D>0$，取 $b$ 足够大。对 $\rho=\mathbb P,\nu_e$ 同时有
$$
 \boxed{\quad
 \mathbb E_\rho\left[
  \sup_{|i|,|j|\le R^L\sqrt V}
     \left|\frac{p_{ij}}{g(i)g(j)}-2\mathbf1_{\{i+j\equiv\chi\}}\right|
     +\sup_{|i|\le R^L\sqrt V}
                 \left|\frac{p_i}{g(i)}-1\right|
   \right]\le R^{-D},\qquad
         |\mathbb E_\rho(-1)^\chi|\le R^{-D}.
 \quad}                                                             \tag{1}
$$
所有上确界中的绕数均为整数，等价类都按模二。这是最大**相对**误差的均值界。特别，给定任一所列绕数后，合计表律的总变差改动至多 $C R^{-D}$。给定一对绕数后，与原表律再限制至所需奇偶的总变差距离也至多 $C R^{-D}$。这由条件概率除以无条件概率直接得到。

## 无条件复指数矩

写
$$
        F(z)=\mathbb E\exp(zW/\sqrt V).
$$
下文 $R^C$ 中的幂次可以依赖固定的 $L$ 及辅助圆盘半径所用的幂，但均不依赖 $b$。由[方差图 (1)](variance.md#结论)，
$$
       0<F(\mathrm i y)\le \exp(-R^{-C_0}y^2)
                                     \qquad(|y|\le\pi\sqrt V).
                                                                    \tag{2}
$$
确实 $V\le C M R$，在 $[-\pi,\pi]$ 上 $1-\cos t\ge 2t^2/\pi^2$。

取固定 $Q>L+C_0+10$，置 $T=R^Q$，使 $b$ 充分大。在 $|z|\le 4T$ 上，
$$
            \log F(z)= z^2/2+O(R^C |z|^4/V).                       \tag{3}
$$
说明这个估计无需强度固定的另一处弱层。以 $U_t$ 表[纵向转移](column.md#扭转后的纵向谱隙)除以普通首值，在 $|t|\le c R^{-4}$ 的复圆盘内，沿用[实偏移的首值与周期迹](moderate.md#实偏移的无条件费用)的围道证明。仅用 $U_0$ 的谱隙 $\gamma\ge c R^{-2}$ 和切口每层 $O(R)$ 条键，得
$$
       \operatorname{Tr}U_t^M=\mu(t)^M(1+O(e^{C R^2-c M/R^2})),
$$
其中 $\mu(0)=1$，$|\mu(t)-1|\le\gamma/8$，各项解析。故在此圆盘以零为起点取对数，$\log \mathbb E e^{\mathrm i t W}$ 为模至多 $C M$ 的偶解析函数，二次项恰为 $-V t^2/2$。在半径缩小一半后，余项至多 $C M R^{16}|t|^4$。以 $- \mathrm i z/\sqrt V$ 代入并用 $V\ge M R^{-C}$ 即得 (3)。

## 两个精确矩

给定 $k^\circ$ 的均匀平衡定向用 $\sigma$ 表，记
$$
 \begin{aligned}
    \varphi(z)&=\mathbb E[e^{zW_\sigma/\sqrt V}\mid k^\circ],\\
    A(z)&=e^{-z^2/4}\varphi(z/2).
 \end{aligned}
$$
同一表上的两列 $\sigma,\xi$ 条件独立同律，且 $W_\sigma=W_1+W_2$，$W_\xi=W_1-W_2$。因此 $z=x+\mathrm i y$ 时，精确地有
$$
          \mathbb E_{\mathbb P}\varphi(z/2)=F(z/2)^2,\qquad
          \mathbb E_{\mathbb P}|\varphi(z/2)|^2=F(x)F(\mathrm i y).
                                                                    \tag{4}
$$
用 (3) 得 $|z|\le 2T$ 内
$$
       \mathbb E_{\mathbb P}|A(z)-1|^2
        =e^{-(x^2-y^2)/2}F(x)F(\mathrm i y)
           -2\Re\{e^{-z^2/4} F(z/2)^2\}+1
                                              \le R^C/V .
$$
由于 $A-1$ 整解析，用圆盘上的面积均值不等式，
$$
             \mathbb E_{\mathbb P}
               \sup_{|z|\le T}|A(z)-1|^2\le R^C/V .               \tag{5}
$$
具体地在任一点用半径 $T$ 的小盘，以半径 $2T$ 的总积分除以 $\pi T^2$ 作共同上界。

## 单列的奇偶反演

令 $\pi_n=\Pr(W_\sigma=n\mid k^\circ)$，$x=n/\sqrt V$。当 $n\equiv\chi$，反演区间只取半个周期，在实偏移 $x/2$ 下得
$$
    \sqrt{\pi V}\, e^{x^2/4}\pi_n
       =\frac1{2\sqrt\pi}
           \int_{-\pi\sqrt V}^{\pi\sqrt V}
                      e^{-y^2/4} A(x+\mathrm i y)\,dy .              \tag{6}
$$
在不相合的奇偶上 $\pi_n=0$。在所有 $|n|\le 2R^L\sqrt V$ 上用 (5) 处理 $|y|\le T/2$ 的部分。其余部分由 (4) 有
$$
  \left\|e^{-y^2/4} A(x+\mathrm i y)\right\|_{L^2(\mathbb P)}
                 =e^{-x^2/4}\sqrt{F(x) F(\mathrm i y)}
                                  \le C e^{-R^{-C_0}y^2/2}.
$$
对 $y$ 积分且对所有所需的整数 $n$ 求和，至多付固定多项式乘 $e^{-c R^{2Q-C_0}}$。$b$ 虽然可大，始终是固定常数。综上
$$
    \mathbb E_{\mathbb P}\sup_{|n|\le2R^L\sqrt V}
       \left|\sqrt{\pi V}\, e^{n^2/(4V)}\pi_n-
                        \mathbf1_{\{n\equiv\chi\}}\right|^2
                                                 \le R^C/V .       \tag{7}
$$
因 $p_{ij}=\pi_{i+j}\pi_{i-j}$，对 (7) 的误差用 Cauchy，得 (1) 第一项至多 $R^C/\sqrt V$。

只指定 $W_1=i$ 时，给定表的指数矩为 $\varphi(z/2)^2$。对 $x=i/\sqrt V$ 反演完整周期，得
$$
         \frac{p_i}{g(i)}
              =\frac1{\sqrt{2\pi}}\int_{-\pi\sqrt V}^{\pi\sqrt V}
                      e^{-y^2/2} A(x+\mathrm i y)^2\,dy .
$$
中心部分以 (5) 和 Cauchy 控制 $A^2-1$ 的一阶绝对矩，尾部用上面同一二次矩，故此项的最大误差均值也至多 $R^C/\sqrt V$。这样不必用另一个绕数的极小无条件尾概率去除当前整数点的质量。

## 改权的尾部

为在 $\nu_e$ 下保留这些相对误差，不能只在可能非常罕见的单个整数上使用概率至多一。以下给 (1) 左侧方括号内的非负量取名 $Y$，有粗界 $Y\le C V e^{R^{2L}}$。由[差列闭迹上界 (5)](variance.md#绕数的对称差)，任取足够大的固定 $l>2L+6$，可写成上界
$$
                0\le B_e\le R^{C_l}+Z,\qquad
         Z\ge0,\quad \mathbb E_{\mathbb P} Z\le e^{-R^{2L+1}} .
$$
事实上对第二份物理流中经过 $e$ 的闭迹，只要其纵距不超过 $R^l$，且这些层的总箭数不超过 $R^{l+4}$，(5) 中被条件平均的量就至多是该箭数的三次幂。前一例外由纵向闭迹尾，后一例外由 $O(R^{l+2})$ 条键的总箭数指数矩控制。用总箭数的固定次矩支付这部分后再条件平均即可。这里预先令 $b>l+2$。结合 $\mathbb E B_e\ge R^{-C}$，
$$
           \mathbb E_{\nu_e}Y\le R^{C'}/\sqrt V+
                                C R^{C'}V e^{R^{2L}-R^{2L+1}}.
$$
因此可使两种律下的误差都小于 $R^{-D}$。

最后 $\mathbb E_{\mathbb P}(-1)^\chi=F(\mathrm i\pi\sqrt V)^2$。对改权利用[两个对称差](variance.md#绕数的对称差)，有
$$
 \mathbb E_{\mathbb P}(-1)^\chi B_e=
   \mathbb E_{\mathbb P}
       \left[(-1)^{W_1+W_2}
       (N_e^{(1)}-N_e^{(2)})(W_1^2-W_2^2)\right].
$$
展开后是两份独立真空的乘积。每一份中的 $1,N_e,W^2,N_eW^2$ 插入乘 $(-1)^W$ 的期望，模都至多为 $C(1+M R)^2 F(\mathrm i\pi\sqrt V)$。这是对真实角配分在相位 $\pi$ 处作至多两次相位导数和一次该键的对数强度导数，实角图的作用导数逐点有界。由 (2) 及改权分母下界即得 (1) 的奇偶结论。
