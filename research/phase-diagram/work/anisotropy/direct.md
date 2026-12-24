# 一个端点上的谐波比与平方磁化归一

**研究推导，待复核。** 在任意有限图的各向同性单位球面铁磁中，$N\ge2$，各点可有非负同轴场 $h_jX_j$。固定点 $i$，取 $Y$ 为任一与 $X$ 正交的轴。记
$$
       c_l=\langle(X_i+\mathrm i Y_i)^l\rangle,\qquad
          M=c_1,\quad A=c_2.
$$
若 $M>0$，则
$$
  \boxed{\qquad
      \partial_{h_i}(c_{l+1}/c_l)>0\quad(l\ge0),\qquad
                  \partial_{h_i}(A/M^2)\ge0 .
       \qquad}                                                       \tag{1}
$$
第二式强于 $\partial_{h_i}(A/M)\ge0$。等价地，在任意两个已连通端点上，给它们的直接边加正强度，结论对归一化端点球谐成立。本文只变动这一条直接边。对于圆周模型的 $A/M$，[共端点证明](../thermal/terminal.md)还允许另一端在其余任一位置。一般分量的任意共端点结论仍待证。

## 维数移动和一阶比值

把纵场接到共同鬼点，固定鬼点自旋为第一轴。记 $x=X_i$，其先验 $\omega_N$ 在 $(-1,1)$ 密度正比于 $(1-x^2)^{(N-3)/2}$。两端有效权记为 $K(x)$，改动 $h_i$ 相当于乘 $e^{s x}$。用[角核的负实根逼近](../../../ising-to-o-n/work/infrared/sharpness/stein-angle.md#角核)和[圆周端角](../../../ising-to-o-n/work/longitudinal-zero/terminal.md#圆周和展开中心)，$K$ 可由正常数乘一批 $x+d_r$ 的乘积在复紧集上一致逼近，每个 $d_r>1$。各固定导数有相同逼近，由实根交错及 Cauchy 公式得到。$M>0$ 时各阶角谐波和所需导数均严格正，见上述[两端角核 (1)](../../../ising-to-o-n/work/longitudinal-zero/terminal.md)。

由[球谐的维数移动](../../../ising-to-o-n/work/longitudinal-zero/terminal.md#球谐的维数移动)，
$$
            \frac{c_{l+1}}{c_l}=
      \frac{\int x K^{(l)}(x)\,d\omega_{N+2l}(x)}
           {\int K^{(l)}(x)\,d\omega_{N+2l}(x)} .
$$
对直接边求导，得到右侧概率下 $x$ 与
$$
                    x+l\,K^{(l-1)}(x)/K^{(l)}(x)
$$
的协方差，$l=0$ 时第二项略去。因 $K^{(l-1)}$ 对数凹，后项非降，所以该协方差至少为 $x$ 的方差，得第一式。

## 将三个矩压到纯幂

下文记 $n=N$，$m=\mathbb E x$，$R=\mathbb E x^2$，$T=\mathbb E x^3$，期望按 $K\,d\omega_n$ 归一。$m=M$，$A=(nR-1)/(n-1)$。将 (1) 第二式微分展开，只需
$$
             D=m(T-mR)-2(R-1/n)(R-m^2)\ge0.                         \tag{2}
$$
拟用权 $(x+d)^p$ 或 $e^{\lambda x}$ 匹配头两个矩，再对第三矩给下界。

在 $-1<x<1$ 令 $g=K'/K>0$。由上节的逼近，
$$
                  g\ \text{非增},\qquad
         (1+x)g\ \text{非降},\qquad 1/g\ \text{凹}.
$$
最后一项对 $g=\sum_r(x+d_r)^{-1}$ 即 $gg''\ge2(g')^2$，用 Cauchy 得到。每个 $1\le d<\infty$，唯一选 $p>0$ 使 $(x+d)^p$ 的均值为 $m$。这是因为增加幂次严格提高均值，且可从零到趋近一。$(d,p)$ 的选择连续；$d\to\infty$ 时 $p/d$ 趋向使 $e^{\lambda x}$ 匹配该均值的唯一 $\lambda>0$。后一句也可由先固定两侧的 $\lambda$，用 $(1+x/d)^{\lambda d}\to e^{\lambda x}$ 夹逼得到。

在 $d=1$ 时，$K/(1+x)^p$ 先降后升，因为其对数导数的符号是 $(1+x)g-p$ 的符号。因此原分布二阶矩至少为该替代分布的二阶矩。实际上同质量、同均值的两个不同连续密度之差至少要两次变号，给定的形状只允许 $+,-,+$，用两根为变号点的首一二次式相乘即可。与指数替代权比较时，对数密度比为凹，变号次序反向，故原二阶矩不超过指数替代的二阶矩。连续取中间参数可以匹配 $m,R$。

若匹配时用有限 $d$，比较
$$
                    g-p/(d+x)
$$
的符号。它与 $(d+x)/p-1/g$ 同号，后者凸，故对数密度比至多有先升、再降、最后再升三段。两密度若不同，因前两矩及质量相同，变号至少三次，次序只能是 $-,+,-,+$。用变号点构造首一三次式，得原 $T$ 至少为匹配的 $T$。若匹配时为指数权，前面的二阶矩比较只有两密度相同才取等。因此只要对纯幂和指数证明 (2)。因原 $A>0$，匹配的纯幂必有 $p>1$。这由 $\int (n x^2-1)(x+d)^p\,d\omega_n$ 与 $p(p-1)$ 同号得到，对 $d>1$ 分部两次即可；$d=1$ 时直接用 Beta 矩。

## 纯幂的微分比较

现取 $p>1$ 固定，$d>1$。记 $a=(nR-1)/(n-1)$，$z=m^2$。对角密度分部积分给
$$
 \begin{aligned}
      R&=\frac{1+p-d(n-1)m}{n+p},
      & T&=\frac{(2+p)m-d(nR-1)}{n+p+1},\\
      a&=\frac{p-n d m}{n+p},
      & \frac{dm}{dd}
              &=\frac{d m(n-1)+(n+p-1)m^2-p}{d^2-1}.
 \end{aligned}                                                       \tag{3}
$$
具体可对 $x^j (1-x^2)^{(n-1)/2}(x+d)^{p+1}$ 取 $j=0,1$ 作全导数。末式先用 $dm/dd=p[1-(d+m)\mathbb E(1/(d+x))]$，再将上面 $j=0$ 的积分中幂次换为 $p$ 求出倒数期望。

置
$$
 \begin{aligned}
   B&=n(n+p)-2(p+1),\qquad C=np+2(n+p+1),\\
   H&=p+1+a(n+p+1),\qquad F(a)=\frac{a(Ba+C)}{nH}.
 \end{aligned}
$$
将 (3) 代入 (2) 即有
$$
                D=\frac{(n-1)H}{n(n+p+1)}[z-F(a)] .
$$
在 $z=F(a)$ 时，对方括号沿 $d$ 求导，得到
$$
   \frac{d}{dd}[z-F(a)]
       =-\frac{2a(1-a)^2(p+1)(n+p+1)}
                     {m n^2(d^2-1)H^3}\,
               [C+2a(n^2+2np+n+2p^2+2p)-Ba^2]<0 .                  \tag{4}
$$
为便于核对，用
$$
        F'(a)=\frac{(2Ba+C)H-a(Ba+C)(n+p+1)}{nH^2}
$$
写左边为 $2m\,dm/dd+n F'(a)(m+d\,dm/dd)/(n+p)$，以 $ndm=p-(n+p)a$ 和 $m^2=F(a)$ 化简即得 (4)。$0<a<1$ 且中括号的正一次项系数大于 $B>0$，给出严格符号。

最后在 $d\to\infty$，
$$
      m\sim\frac{p}{nd},\qquad a\sim\frac{p(p-1)}{n(n+2)d^2},
      \qquad z-F(a)\sim
          \frac{2p(p+n+1)}{n^2(n+2)(p+1)d^2}>0 .
$$
因 (4) 排除任何从非正到正的穿越，故整个 $d>1$ 上 (2) 成立。令 $d\downarrow1$ 给出端点。再令 $d\to\infty$ 而 $p=\lambda d$，由紧支撑上的矩收敛得到指数权的结论。这就完成了 (1)。
