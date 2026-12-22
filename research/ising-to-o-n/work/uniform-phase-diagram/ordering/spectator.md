# 给单色圈保留小的平方偏移

取[单圈四阶比较](color.md)的有限零场铁磁图，$3\le N<\infty$。仍记 $z=2/N,\ b=1-z$，$S=\sum_\ell w_\ell^2,\ U=\sum_\ell w_\ell^4$，$\Phi(f)=\log\mathbb E\prod_\ell f(w_\ell)$。本页的目标是在给真实旋转平面加偏移时，从其余颜色多取一份二次响应。不能在每枚圈上一直乘二次指数，单个很长的圈会使这个期望发散。以下为研究证明，待复核。

## 一　任意单色权的倍增

对实 $t\ge0$ 和正的偶函数 $W$，写
$$
             H(t,W)=\Phi\big(z\cosh(t\,\cdot)+b W\big).
$$
只用至多指数增长的 $W$。有
$$
 \boxed{\quad
              H(2t,W)\ge4 H(t,W^{1/4}).
       \quad}                                                        \tag{1}
$$
更一般地若 $W_1,W_2$ 有一致正下界，
$$
     4H(t,W_1)\le H(2t,W_2)
               +3\Phi\big(z+b(W_1^4/W_2)^{1/3}\big).                 \tag{2}
$$
给定[两块半径及余块全部圈](color.md#一只在未用的颜色上读条件方差)，记资料为 $\mathcal C$，余块圈集为 $\mathcal C_0$。则
$$
       e^{H(t,W)}=\mathbb E_{\mathcal C}
               \left[e^{P_{\mathcal C}(t)}
                             \prod_{\ell\in\mathcal C_0} W(w_\ell)\right],
$$
其中 $P_{\mathcal C}$ 为一张固定边权圆周图的增压。由[双定向式 (1)、(3)](../../continuity/cumulant.md#四阶张量)，$P_{\mathcal C}(2t)\ge4P_{\mathcal C}(t)$。用四次 Jensen 给 (1)，或用指数为 $4,4/3$ 的 Hölder 得 (2)。

还有一份关于余块记录的相对熵结论。记 $H_0(t)=H(t,1)$。以 $\omega_t$ 表 $\mathcal C$ 的律乘上 $\exp(P_{\mathcal C}(t)-H_0(t))$。则
$$
 \begin{aligned}
 H_0(2t)-4H_0(t)
   ={}&3 D(\omega_t\Vert\omega_0)+D(\omega_t\Vert\omega_{2t})\\
      &+\mathbb E_{\omega_t}
                         [P_{\mathcal C}(2t)-4P_{\mathcal C}(t)] .
 \end{aligned}                                                       \tag{3}
$$
按密度直接展开即可。三项都非负，故它们各自除以 $t^2$ 后在任意二进区间的和都由 $4H_0(2t_{\max})/(2t_{\max})^2$ 上控。这里控制的是圈及半径联合记录，也可再投影。

## 二　截断平方

对 $0<\delta<\delta_N$，置
$$
       W_\delta(x)=\exp\big(\min(\delta x^2,1/(16\delta))\big),
           \quad f_\delta(x)=z\cosh x+bW_\delta(x),
           \quad H_\delta(t)=\Phi(f_\delta(t\,\cdot)).
$$
存在 $C_N,c_N>0$，使 $\epsilon=C_N e^{-c_N/\delta}<1/2$ 时
$$
 \boxed{\quad
      \frac{H_\delta(2t)}{(2t)^2}
          \ge (1-\epsilon)^2
                    \frac{H_\delta((1-\epsilon)t)}{((1-\epsilon)t)^2}.
       \quad}                                                        \tag{4}
$$
事实上在 $|x|\le1/(8\delta)$ 有 $W_\delta(2x)^{1/4}=W_\delta(x)$。否则用 $W_\delta(x)\le e^{|x|/4}$，及
$$
       z[\cosh x-\cosh((1-\epsilon)x)]
                           \ge c z\,\epsilon |x| e^{|x|/2}.
$$
取 $c_N$ 充分小，此差便能支付 $bW_\delta((1-\epsilon)x)$。故对所有实 $x$，
$$
         z\cosh x+b W_\delta(2x)^{1/4}
                                  \ge f_\delta((1-\epsilon)x).
$$
把这点态比较用到 (1) 即得 (4)。另外一致有
$$
      1\le\frac{f_\delta(x)}{z\cosh x+b}\le 1+C_N\delta,
       \qquad
      \log f_\delta(x)\ge (z/2+b\delta)x^2-C_N x^4 .                 \tag{5}
$$
前式用 $W_\delta-1\le\delta x^2 e^{|x|/4}$，后式在单位区间 Taylor，外部用非负性。

## 三　有限尺度的增益

记 $u=t((1-\epsilon)/2)^j$，$j\ge0$。连续使用 (4)，最小参数处用 Jensen 和 (5)，得
$$
       \frac{H_\delta(t)}{t^2}\ge
         (1-\epsilon)^{2j}\left[
               (z/2+b\delta)\mathbb E S-C_N u^2\mathbb E U\right].
                                                                    \tag{6}
$$
特别当 $t\le1$，原实边表模至多一，支撑的边数为 $V\ge2$，边耦合有固定上界时，取
$$
      \delta=\frac{c'_N}{\log(2+\log V)},\qquad
                    j=\lceil2\log_2 V\rceil .
$$
$c'_N$ 充分小，使 $\epsilon=O((2+\log V)^{-4})$。则
$$
        \frac{H_\delta(t)}{Vt^2}
            \ge (z/2+b\delta)\,\frac{\mathbb E S}V
                                     -O((\log V)^{-2}).             \tag{7}
$$
常数只依赖 $N$ 和耦合上界。事实上 $z\mathbb E S$ 为物理流方差，给定平面外坐标后用实角变分，得 $H_0(s)\le C V s^2$ 于 $|s|\le1$，由逐边取模、$\cosh s-1\le C s^2$ 即得。因此 $\mathbb E S=O(V)$，取 $s=V^{-1/2}$ 得第四矩 $O(V^2)$，由[四阶比较 (1)](color.md)有 $\mathbb E U=O(V^2)$。用 $u\le V^{-2}$ 得 (7)。这里 $V$ 是测试支撑大小，可远小于整图；不需度数界。

(7) 比只读真实平面多出 $b\delta$。它随测试增大而缩小，原因是 (4) 的误差每一步都可能出现，暂不能固定 $\delta$ 迭代到无穷。[三维的压强后果](stiffness-gap.md)利用长方柱把最小参数选成终端参数的固定次幂。
