# 荷二与磁关联之比的跨尺度限制

沿用[轴向荷二下界](harmonic.md)的三维零场自由态、$g_s(n)$ 与 $k_s(n)$。固定 $a\le\beta<\gamma\le\beta_m$，$a>0$。对 $i\ge5$，写 $r_i=2^i$，规定 $q_5=q_6=1$，对 $i\ge7$ 定义 $q_i$，对 $i\ge5$ 定义 $W_i$，公式为

$$
 q_i=\min\left(1,
 \sup_{\beta\le s\le\gamma}
 \frac{g_s(r_i/16)\sqrt{k_s(r_i/128)}}{g_s(32r_i)^2}
 \right),\qquad
 W_i=\max\left(1,\left(\sum_{l\ge i}\sqrt{q_l}\right)^{-2}\right).
$$

发散尾和的倒数按零计。则

$$
 \boxed{\qquad
 \sum_{i\ge5}W_i r_i g_\beta(r_i)
 \le C_a/(\gamma-\beta).
 \qquad}                                                                  \tag{1}
$$

例如，若整个 $[\beta,\gamma]$ 上一致有 $k_s(n)\le C n^{-2\delta}g_s(n)^2$，$\delta>0$，而且 $g_s(n)/g_s(2n)$ 一致有界，则 $\sum_i r_i^{1+\delta}g_\beta(r_i)<\infty$。这使 $g_\beta(n)=o(n^{-1-\delta})$。由[净流倒数和](inverse.md)，若这样的区间满足 $\beta>\beta_\chi$，便必须有 $\delta<1/2$。这里的倍率假设只用于举例。

## 三角式与一段路径

在有限图上给定第三点 $u$，令

$$
 d_u(x,y)=\sqrt{\frac{\langle z_x z_y\bar z_u^2\rangle}
                              {G(x,u)G(y,u)}} .
$$

连通正边图上它不超过一，见[同址访问](excursion.md#开迹和闭迹的计重)结合[访问概率二阶矩](sharpness/flow.md#通行点及其矩)。具体地，带源 $x-y$ 的重图上，$G(x,u)G(y,u)$ 是一次访问概率乘 $G(x,y)$ 的平均，分子是条件访问概率的平方乘 $G(x,y)$ 的平均。它满足三角不等式。证明可用[同号缺损的 Gram 公式](occupation.md#路径和终点读数)，矩阵 $G(x,u)G(y,u)-\langle z_x z_y\bar z_u^2\rangle$ 半正定。两侧除以 $G(x,u)$、$G(y,u)$，将所得矩阵写成 $h_x\cdot h_y$。便有

$$
 d_u(x,y)^2=\tfrac12\|h_x-h_y\|^2+
             \tfrac12(d_u(x,x)^2+d_u(y,y)^2).
$$

经中间点绕行时，把两个端点项放在两个正交方向，中间点项可略去，欧氏三角不等式即得所需结论。$d_u(x,x)$ 可以非零。由局部收敛，这些事实传到无限自由态。

取 $R=2^k$，$y=R e_1$，$r=r_i$，$4r\le R$。考虑内锥中的 $u=t e_1+z$，$r\le t<4r$，$z_1=0, |z|_\infty\le r/2$，另要求 $t\le R/2$。对 $s\in[\beta,\gamma]$ 有

$$
 d_u(0,y)^2\le C/W_i.                                                       \tag{2}
$$

为证，先注意只要两点 $x,x'$ 与 $u$ 的一范数距离不超过 $32r_l$，并有同一坐标向同一侧离 $u$ 至少 $r_l/4$，就有 $d_u(x,x')\le C\sqrt{q_l}$。取这方向上离 $u$ 距离 $r_l/8$ 的反射面，荷二的反射平方范数是 $k_s(r_l/4)$，另两腿的反射平方范数至多 $2g_s(r_l/4)^2$，分别按[反射分离](harmonic.md#将重荷单独放在反射面另一侧)及同号荷配对。分母两因子各至少 $g_s(32r_l)$，遂得所称界。

平移 $u$ 到原点后，从原 $0$ 出发，依次经过
$(-r,r,0),(r,r,0),(r,0,0)$，这三步均满足上条在 $l=i$ 的条件。再沿正第一轴作二进倍增，最后从 $(R,0,0)$ 接到原 $y$。每一步满足相应 $l$ 的条件。对 $d_u$ 用三角不等式，再用 $d_u\le1$ 即得 (2)。

## 加权温度微分

对 $R=2^k$ 定义 $b_k^2=R g_s(R)$，$A_k=\sum_{j=5}^k W_j b_j^2$。记 $v=u+e_1$。合并[内壳微分 (3)–(5)](../os/temperature.md#沿内锥的单边代价)和 (2)，可将每一段梯度的下界乘 $c_a W_i$。具体地，相邻端点移荷和 (2) 给

$$
 \langle z_0 z_y\bar z_u\bar z_v\rangle
 \le C_a G_s(u)G_s(y-u)/W_i
 \le C_a G_s(u)G_s(y-v)/W_i .
$$

因 $G_s(u)\ge G_s(v)$，$G_s(y-v)\ge G_s(y-u)\ge g_s(R)$，行列式给单边下界
$c_a W_i g_s(R)(\sqrt{G_s(u)}-\sqrt{G_s(v)})^2$。对 $5\le i\le k-3$ 取整段 $[r,4r)$，沿线求和，各边至多计两次，得几乎处处

$$
 \frac d{ds}\log g_s(2^k)
    \ge c_a\sum_{i=5}^{k-3}W_i(b_{i+1}-2^{-1/2}b_{i+2})^2 .                   \tag{3}
$$

下标平移需要处理。将最初定义的 $q_i$ 适当放大可以去掉它，下面直接说明原定义可行。在 (2) 的三步绕行和倍增中，可以把最初半径 $r_i$ 改取 $2r_i$，因为原 $0$ 的第一坐标距离至少 $r_i$，且原 $y$ 的第一坐标距离至少 $R/2$。这样上面 (2) 实际可用 $W_{i+1}$。于是 (3) 的 $W_i$ 也可换为 $W_{i+1}$。利用 $W_j$ 不减，和不等式

$$
 W_j(b_j-c b_{j+1})^2
 \ge (1-c)W_j b_j^2-c(1-c)W_{j+1} b_{j+1}^2,
 \qquad c=2^{-1/2},
$$

相加后得
$$
 \frac d{ds}\log g_s(2^k)
 \ge c'_a A_k-C_a\big( W_5 b_5^2+W_{k-1}b_{k-1}^2+W_k b_k^2\big)
                                                                            \tag{4}
$$
对 $k\ge8$ 成立，较小的 $k$ 只用左侧非负。

最后需要控制各单项。对 $s\le(\beta+\gamma)/2$ 有
$$
 W_i b_i^2\le C_a/(\gamma-\beta).                                           \tag{5}
$$
这里不能把 $g_s(r_i)$ 与 $g_s(32r_i)$ 直接当成可比。若 $W_i=1$，用红外上界即可。否则 $W_i\le1/q_i$，且 $q_i<1$、$i\ge7$。对任意 $\beta\le s<t\le\gamma$，记 $f(s)=r_i g_s(r_i)$，由 $q_i$ 的定义及[轴向荷二下界 (1)](harmonic.md#结果)，

$$
 q_i\ge\frac{\sqrt{k_t(r_i/128)}}{g_t(32r_i)}
     \ge c_a(t-s)\frac{f(s)^2}{f(t)}.                                       \tag{6}
$$

若 $s+4q_i/(c_a f(s))\le\gamma$，由当前逆温度 $s$ 起每次增加 $2q_i/(c_a f(s))$，其中 $s$ 在每步更新。(6) 使每次 $f$ 至少加倍，故全部步长之和至多 $4q_i/(c_a f(s))$。这与 $f$ 有界矛盾。因此 $f(s)\le 4q_i/(c_a(\gamma-s))$，即证 (5)。

对 $k=5,\ldots,K$，将 (4) 乘 $W_k b_k^2$ 相加，应用 (5) 及 $\sum_{k=5}^K W_k b_k^2 A_k\ge A_K^2/2$，得
$$
 A_K'\ge c_a A_K^2-C_a A_K/(\gamma-\beta)
 \qquad\text{在 }[\beta,(\beta+\gamma)/2]\text{ 上几乎处处}.
$$

若 $A_K(\beta)$ 超过 $2C_a/(c_a(\gamma-\beta))$，由单调性，右侧在整个区间至少是 $c_a A_K^2/2$。对 $-1/A_K$ 的导数积分便得 $A_K(\beta)\le4/(c_a(\gamma-\beta))$。此上界或先前的阈值均与 $K$ 无关，送 $K\to\infty$ 即得 (1)。

当 $q_i$ 开平方后的尾和发散时，(1) 只给出原有的内壳温度估计。该结论没有证明两阈值相等。
