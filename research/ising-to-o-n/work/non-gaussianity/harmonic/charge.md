# 三比一亏损过小时的高荷下界

**研究推导，待复核。** 取[实角导数](phase.md#实角导数与倒根在短区间内的质量)的两窗、$m,\epsilon$。这里 $m>0$，
$$
 \ell_j=\frac{\langle z_f^j\bar z_w^j\rangle}{j!\,L^j},\qquad
 \Psi(s)=\sum_{j\ge0}\ell_j s^j/j!,\qquad m=1-\ell_2 .
$$
存在绝对常数 $C_0,C_1$，使每个 $j\ge2$ 满足
$$
 \boxed{\quad
     \epsilon\le m\exp[-C_0(1+\sqrt{mj})]
       \quad\Longrightarrow\quad
    -\log\frac{\ell_j}{\ell_{j-1}}\le C_1\min\{mj,\sqrt{mj}\},
    \qquad
    -\log\ell_j\le C_1 j\min\{mj,\sqrt{mj}\}.
       \quad}                                                       \tag{1}
$$
这里 $C_1$ 可以统一放大。于是对每个 $\alpha>0$，均可选固定 $K=K(\alpha)$ 充分大，使得仅在 $j=\lceil K/m\rceil$ 一阶的
$$
              \ell_j\le \exp[-\alpha m j(j-1)]
       \quad\Longrightarrow\quad
                 m\lesssim_\alpha\epsilon .                         \tag{2}
$$
确实 $mj\in[K,K+1]$，大 $K$ 时 $\alpha m(j-1)> C_1\sqrt{mj}$。这是一条有条件的两份单腿乘积界。若有序列 $m\to0$、$\epsilon=o(m)$，就不能将[可细分时的固定阶荷比](../duplicate/interpolate.md#细分条件)中 $\theta^{\binom j2}$ 的规律按 $\theta=1-m$ 一致推至所有固定 $K$ 的 $j=\lceil K/m\rceil$，甚至只取对数上界也不行。该处的固定阶结论本身不给 (2) 的前提。

## 角曲率随实强度的增长

写
$$
        p(t)=m\log\Psi(e^t/m),\qquad
        \mu=a\delta_0+\sum_i\gamma_i\delta_{\gamma_i/m}.
$$
由[短带估计 (1)](phase.md)的第二行及乘积分解，
$$
      p''''(t)\ge-C(\epsilon/m)e^{2t},\qquad
      p''(t)=e^t\int\frac{d\mu(x)}{(1+e^t x)^2}.
$$
$\mu$ 为均值一的概率测度，故 $p''(0)\ge1/4$，而 $p''(-2)\le e^{-2}$。取绝对常数 $C'$ 足够大，$p''(t)+C'(\epsilon/m)e^{2t}$ 凸。由 $[-2,0]$ 上的割线斜率，对 $t\ge0$，
$$
           p''(t)\ge \tfrac14+c t-C'(\epsilon/m)e^{2t}.
$$
由此在 $(\epsilon/m)e^{2t}\le c'$ 的正半轴区间，$p'(t)\gtrsim t^2$。另有 $p'(0)=\int (1+x)^{-1}d\mu\ge1/2$。

## 从平均次数到逐个系数

由[无碰撞表示](../duplicate/interpolate.md#同一对窗的无碰撞概率)及 Newton 不等式，$\ell_j$ 无内零且 $\ell_j/\ell_{j-1}$ 不增。在强度 $s=e^t/m$，取非负整数分布
$$
             \Pr(Y=k)=\frac{\ell_k s^k}{k!\,\Psi(s)} ,
                         \qquad
             \mathbb E Y=p'(t)/m.
$$
若 $mj\ge1/2$，取 $t=C_2\sqrt{mj}$，再使 (1) 中 $C_0$ 足够大。按上一节可以让 $\mathbb E Y\ge 2j$。此时 $\ell_{j-1}>0$ 且 $\ell_j/\ell_{j-1}\ge j/(2s)$。否则从 $j-1$ 开始每份概率至下一份至多乘 $1/2$，逐尾求和给 $\mathbb E Y\le j$。于是
$$
           -\log(\ell_j/\ell_{j-1})\le C_2\sqrt{mj}+\log(2/(mj)).
$$
这给所求范围内的比值界。

若 $mj<1/2$，则无条件有 $\ell_j/\ell_{j-1}\ge1-(j-1)m$。在无碰撞表示的有限概率表中，取前 $j-1$ 抽互异的条件律，任意一抽落在 $i$ 的概率正比于 $\gamma_i$ 乘删去 $i$ 后第 $j-2$ 次初等对称式。该乘子随 $\gamma_i$ 不增，故该抽所占原子质量的条件均值至多 $\sum\gamma_i^2$。求和给所述下界，有限逼近过极限即可。两种范围合并，逐次取积即为 (1)。
