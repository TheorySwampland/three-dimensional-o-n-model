# Q1　有大闭环时开链的长度分布

沿用[共同极限](competition.md)，取 $u=1$，$s\ge0$，$\beta_n\to\beta$ 有序。记 $m=m_*(\beta)$、$\alpha=m/(2d)$，令
$$
                  w=\max(\alpha,s),\qquad z=\alpha/w .
$$
在 $\mathbb Q_n^{s,1}$ 下只计场腿之间的开链，置
$$
              \mu_n=\frac{2}{hV}\sum_{P\ {\rm open}}\delta_{h\ell_P}.
$$
则
$$
   \boxed{\qquad
        \mu_n\ \xrightarrow{\ \mathbb P\ }\
              m z\,w e^{-wx}\mathbf1_{x\ge0}\,dx .\qquad}                   \tag{1}
$$
对固定有界连续测试函数和半直线指标，任一固定正偏差的概率至多为 $\exp(-c_1 hV)$。连续多项式增长测试函数的积分在 $L^1$ 中收敛。特别，在 $s>\alpha$，开链的归一化尾分布变成 $e^{-s x}$，与逆温无关，虽然开链总数的系数 $m z$ 仍随逆温变化。这里固定的是场强与奖励系数之比，没有在固定正场下取长链极限。

## 一　加入第三根轴

固定 $r\ge0$ 与 $-1<t<1$。把 $Y,Z$ 两根横轴的格边强度分别乘 $e^{s h}$、$e^{-r h}$，场换成 $h(X+\sqrt t\,Z)$，负 $t$ 用 $\sqrt t=\mathrm i\sqrt{-t}$。暂时不指定闭环。记新配分与原零场配分比为 $R_n(t)$。按[实虚横场的图展开](recolor.md#二实横场和虚横场)，相对原正场图每个闭环和开链分别给因子
$$
 B_C=\frac{N-2+e^{sh\ell_C}+e^{-rh\ell_C}}N,\qquad
                        1+t e^{-rh\ell_P}.
$$
这些因子严格正。以这份正权归一化记为 $\mathbb P_t$。由[分离指定环的同一个估计](competition.md#三用两根横轴分离另一些闭环)，
$$
 \begin{split}
 & Z_n(s,1)\mathbb E_{\mathbb Q_n^{s,1}}\left[
     e^{(s-r)h K_{\rm cl}'/N}
                   \prod_P(1+t e^{-rh\ell_P})\right]\\
 &\hspace{35mm}\le N R_n(t)\,\mathbb E_t(K/V).                            \tag{2}
 \end{split}
$$
最后的平均一致有界，包括负 $t$。事实上 $\mathbb E_t e^K$ 的分子将所有格边强度乘 $e$，取绝对值上界至多 $e^{CV}$ 乘零场配分，分母至少包含空图，零场配分至多 $e^{CV}$。用 Jensen 即可。这样不用对复场的自旋读数取正性。

## 二　共同的切线

要证
$$
 \limsup_n\frac{\log R_n(t)}{hV}
     \le (s-r)c+F(s,1)+t\,\frac{m z}{2}\frac{w}{w+r}+o(|t|)
                                      \qquad(t\to0^\pm).                   \tag{3}
$$
对 $t\ge0$，扣去 $(s-r)c$ 后，由[压强割线](recolor.md)的上界只需最大化
$$
             m(x+\sqrt t\,v)+d(s y^2-rv^2),
      \qquad x^2+y^2+v^2\le1 ,
$$
$x,y,v$ 为方向的 $X,Y,Z$ 坐标。加上非负的 $dw(1-x^2-y^2-v^2)$，$y^2$ 的新系数非正。对 $x,v$ 各自完成平方，得
$$
           dw+\frac{m^2}{4dw}+t\frac{m^2}{4d(w+r)}
           = F(s,1)+t\,\frac{m z}{2}\frac{w}{w+r}.
$$

对 $t=-a^2<0$，令 $B=a w/(w+r),\ A=\sqrt{1+B^2}$。按[复旋转](recolor.md)作
$$
           X\mapsto AX-\mathrm i B Z,\qquad
           Z\mapsto\mathrm i B X+A Z .
$$
保持 $Y$ 轴不动。取模后实部的支撑上界扣去 $(s-r)c$ 为
$$
         \max_{x^2+y^2+v^2\le1}
         \{m(A-aB)x+d(s y^2-r A^2v^2+r B^2 x^2)\}.
$$
在 $a=0$，所有最大点的 $x=z$，且只要 $r>0$ 就有 $v=0$。因此按 $a^2$ 展开时最大值的一阶系数等于在这些最大点上计算的共同系数。确实取任意收敛最大点子列，极限为零扰动时的最大点，未扰动部分不超过原最大值，余项在紧球上一致。写 $b=w/(w+r)$，所得系数为
$$
  m z(b^2/2-b)+d r b^2 z^2=-\frac{m z}{2}\frac{w}{w+r},
$$
因 $m=2dwz$。从而得到 (3)。

## 三　集中与条件分布

设 $D_n=(hV)^{-1}\sum_P e^{-rh\ell_P}$。在 (2) 左边的期望内取对数再除以 $hV$，下界为
$$
         (s-r)\frac{K_{\rm cl}'}{NV}+tD_n-Ct^2\frac J{hV}
                    \qquad(|t|\le1/2).
$$
由[共同极限式 (3)](competition.md)，前项指数集中于 $(s-r)c$，最后一项除 $t^2$ 后以相同精度有界。若 $D_n$ 与 (3) 右边的斜率偏离 $\epsilon$ 以上，在相应一侧取足够小而固定的 $t$，使 $t^2$ 项与 $o(|t|)$ 之和不超过 $|t|\epsilon/3$，再把前项的误差压到 $|t|\epsilon/3$。用 (2)、(3) 以及 $\log Z_n(s,1)/(hV)\to F(s,1)$ 即得指数小的概率上界。因此
$$
                  \mu_n(e^{-rx})\to m z\,\frac{w}{w+r}.
$$
取整数 $r\ge0$，在 $e^{-x}\in[0,1]$ 上作多项式逼近，按[指数长度律第三节](recolor.md)得到 (1) 的有界测试结论。

按 $J$ 将图乘权再均匀选一枚场腿。给定指定闭环走法，剩余图是相应升维模型，选腿仍按其场腿数乘权。此时[逐步终止式 (9)](recolor.md)仍成立，前缀的改维表还要加上指定环的访问表。改维后纵向单点均值仍在 $[0,1]$，故所选链的尾概率至多 $(6\beta_n/(6\beta_n+h))^l$，其中 $l$ 是步数门槛。再用 $\mathbb E_{\mathbb Q_n^{s,1}}J/(hV)\to m z$ 即得多项式增长测试的 $L^1$ 收敛。

## 四　长开链的额外温度亏损只出现在分界一侧

在同样的 $\mathbb Q_n^{s,1}$ 中用至少走 $u/h$ 步的开链条数乘权并归一化，记期望为 $E_{s,u}$，$E_{s,0}$ 则只按场腿数乘权。由 (1) 及有限体积的对数导数，在任意两个有序端点 $a<b$，有
$$
 \boxed{\quad
 \lim_n\int_a^b (E_{s,0}K-E_{s,u}K)\,\frac{d\beta}{\beta}
        =u\,[\max(s,\alpha_b)-\max(s,\alpha_a)] .\quad}              \tag{4}
$$
参数 $s,h,u$ 在积分内固定。确实比值为 $u$ 门槛以上开链的期望条数除以全体开链期望条数，端点极限为 $e^{-u\max(s,\alpha)}$。求导时也计入指定闭环的副本，选环的 $\ell_L/V$ 和奖励均无显式 $\beta$ 依赖。对非空门槛，任意大长度的开链和指定闭环可同时实现。

若重入，令 $a$ 有序，$b$ 从同一分支趋向有限右端，$\alpha_b\to\infty$。在 $s\ge\alpha_b>\alpha_a$，(4) 为零。若 $u>0$ 且 $s$ 固定，(4) 则趋正无穷。进一步，把 $s$ 改为两个固定值 $s_2>s_1>0$，以前者减后者，右侧恰为
$$
      u\int_{s_1}^{s_2}
         (\mathbf1_{\{\alpha_b<v\}}-\mathbf1_{\{\alpha_a<v\}})\,dv .
$$
故能在某个有序起点 $a$ 上，对任意靠近假想右端的 $b$，选取 $\alpha_a<s_1<s_2<\alpha_b$，使两份热亏损之差趋于 $-u(s_2-s_1)$。如果能证明该差在任一这样的区间有严格更大的下界，就会排除这一次跨越。此处得到的是积分恒等式，尚无所需下界。
