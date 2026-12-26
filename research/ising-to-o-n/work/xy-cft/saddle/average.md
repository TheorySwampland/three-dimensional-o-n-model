# 完整盒的内点上界与尺度比上的增长下限

**条件推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)和[标准柱曲率界 H](../../os/vector/twist.md)。记全格复二点与真二荷二点平方根的轴值为 $g_s,b_s$，$\Gamma_s=s^3 b_s$。以下比较发生在原格，尚未从 W 与 H 推出所需的尺度比上界。

取 $Q_r=[-r,r]^3\cap\mathbb Z^3$，$f_r$ 为均匀概率。有限自由子图在 $Q_{Bs}$ 内保留全部原格键与单位振幅，其余地方允许任意逐边削弱。$B$ 固定充分大。令 $G$ 为此图的复二点，$w$ 是盒外一枚点，记
$$
           A_y=G(w,y),\qquad a(r)=G(w,f_r).
$$
只用 $a(s)>0$ 的图。对整数 $K\ge2$，定义
$$
     M(K)=\sup \frac{a(r)}{a(s)},\qquad
              1\le r\le s\le K r ,
$$
上确界遍历所有这样的图、$w$ 和整数 $r,s$。每个 $M(K)$ 由体积比有界。若
$$
      \liminf_{K\to\infty} M(K)\frac{\log\log K}{\log K}=0,
                                                                    \tag{1}
$$
则有统一内点上界
$$
                     \boxed{\quad A_0\le C a(s).\quad}              \tag{2}
$$
反之，(2) 由[任意弱端的单点下界](../arm/point.md#固定起点只增加一个三点项)立即给 $\sup_K M(K)<\infty$。因此若 (2) 失败，**每个充分大的固定尺度比**都必须出现至少 $c\log K/\log\log K$ 的体均值放大。这里 $s$ 的上端没有限制，只随 $s$ 的对数增长的界尚不能代入。下证用[实际时间删圈](../fractal/protect.md)在远处降下一份各内点共用的响应，再平移一列半径的平均，抵掉被换走的一层。

## 在远处标记一次

取 $D=Q_{\lfloor s/16\rfloor}+\lfloor s/2\rfloor e_1$，以 $H_{wu}(i)=\langle z_i^2\bar z_w\bar z_u\rangle$ 记同号三点。按[双弱端的真实矩 (1)](../wire/pair.md#结论)，普通复桥 $\Pi_{wu}$ 总量 $A_u$，实际时间 $T$ 满足
$$
   Z=\frac{\sum_{i\in D}T_i}{\Gamma_s},\qquad
   \int Z^2\,d\Pi_{wu}\le C\int Z\,d\Pi_{wu}
     =\frac{C}{2\Gamma_s}\sum_{i\in D}H_{wu}(i)
     \le C' A_u .                                                   \tag{3}
$$
$D$ 的尺度与 $s$ 固定倍可比。由[留盒比较](../arm/transfer.md#真实外端)及上述单点下界，有
$$
            A_i\ge c a(s),\qquad G(i,y)\asymp g_s
                    \quad(i\in D,\ y\in Q_{\lfloor s/8\rfloor}) .
$$
用[固定起点的换位 (3)](../arm/point.md#固定起点只增加一个三点项)，对 $y,u\in Q_{\lfloor s/8\rfloor}$，
$$
       H_{wy}(i)\le C H_{wu}(i)+C b_s A_i .
$$
把 $u$ 在这座小盒内均匀平均，按 $i\in D$ 求和，用 (3) 及体积比得到
$$
                    \int Z\,d\Pi_{wy}\le C a(s).                    \tag{4}
$$
右边用大盒平均，哪怕 $A_y$ 远大于它。

现给出一次标记的下界。对 $u\in Q_{\lfloor s/8\rfloor}$，$A_u\le L A_i$ 时有
$$
                    H_{wu}(i)\ge c (1+L)^{-2} b_s A_i .            \tag{5}
$$
这里保留[完整管换腿 (1)](../arm/onepanel.md#只有一端和观察点之间需要保留完整管)中对单点的常数。按该证明在 $i$ 周围的固定比例小盒选一枚 $v$ 和 $\gtrsim s^3$ 枚点 $j\in E$，它们与 $i$、$u$ 隔开固定比例，$v$ 也与 $E$ 分离。对 $j\in E\cup\{v\}$ 有 $A_j\lesssim A_i,\ H_{wj}(i)\gtrsim b_s A_i$。令
$$
       P=2i-w-v,\qquad D_{ab}=\langle z^{P-a+b}\rangle/
                                         \langle z^P\rangle .
$$
对 $a,b\in E\cup\{u\}$，在 $P-a+b,i-v$ 之间从 $i$ 作差向交换，普通 Wick 与当地三点上界给
$$
       D_{ab}\lesssim G(a,b)+g_s(1+A_b/A_i).
$$
故 $D_{uj}\lesssim g_s$，反向 $D_{ju}\lesssim(1+L)g_s$，用[双份乘积](../../infrared/charged.md#证明)得 $D_{uj}\gtrsim g_s/(1+L)$。令 $n=|E|$。用[背景开迹](../../switch/background.md#定理)和当地二点行和，
$$
  \frac{c g_s^2}{(1+L)^2}\left(\sum_{j\in E}D_{jv}\right)^2
    \le 4D_{uv}\sum_{j,k\in E}D_{uj}D_{jk}D_{kv}
    \le C D_{uv} n g_s^2\sum_{k\in E}D_{kv}.
$$
乘回分母便是 (5)。

由 (1) 先固定充分大的一枚 $K_0$ 使 $M(K_0)\le \log K_0$。对 $s\ge2K_0$，取 $r=\lceil s/K_0\rceil$。存在 $u\in Q_r$ 满足 $A_u\le a(r)\le a(s)\log K_0$。此点可用于全部 $i\in D$ 的 (5)。对每个 $y\in Q_r$，由[单端裂腿](../pole/history.md#结论)交换正负端，补满格，有
$$
            H_{yu}(i)\lesssim g_s b_s K_0^{-\alpha}
$$
其中 $\alpha>0$。于是[同号三角](../../large-charge/collisionlimit.md#两条格点比较)给
$$
     H_{wy}(i)G(i,u)
       \ge H_{wu}(i)G(i,y)-A_i H_{yu}(i)
       \ge c' (1+\log K_0)^{-2} g_s b_s A_i .
$$
这里预先把 $K_0$ 选到固定负幂小于主项的一半。按 $i$ 求和，用 (3)、(4) 和 $1-e^{-Z}\ge Z/(1+Z)$ 后的 Cauchy，得到与 $s,y$ 无关的 $\kappa>0$，
$$
       \kappa a(s)\le \int (1-e^{-Z})\,d\Pi_{wy}
                          \le C a(s)\qquad(y\in Q_r).                \tag{6}
$$

## 平移半径的平均

用 (1) 再取任意充分大的一枚 $K$。置
$$
       \Lambda=\lceil(\log K)^d\rceil,\qquad
       N=\lfloor\log K/\log\Lambda\rfloor-1 ,
$$
$d$ 固定充分大，下文要求 $M(K)\Lambda^{-\gamma}$ 充分小，$\gamma>0$ 是[删圈保护 (1)](../fractal/protect.md#单色连通上界)的指数。沿 (1) 的选取有 $M(K)/N\to0$。固定 $K$ 后，对每个 $s\ge1$ 令
$$
       s_j=\max\{1,\lfloor s/\Lambda^j\rfloor\},\qquad
       b(s)=\frac1N\sum_{j=0}^{N-1}a(s_j).
$$
这里 $b(s)$ 与全格二荷轴值 $b_s$ 分开。$s\ge K$ 时对 $j\le N$ 有 $s/s_j\le K$。故 $b(s)\le M(K)a(s)$ 且
$$
     \frac1N\sum_{j=1}^{N}a(s_j)
             \le b(s)+\frac{M(K)}N a(s).
$$

令 $U_T$ 为 $s\le T$ 时同类图上 $A_0/b(s)$ 的上确界，由体积比有限。对 $K\le s\le T$，在远处 $D$ 以剂量 $\mathbf1_D/\Gamma_s$ 删圈，令 $A'_y$ 为所得余图的二点。按[实际剂量的恒等式 (2)](../fractal/protect.md#先读一条普通桥)放弃保护条件，有
$$
                 E A'_y=\int e^{-Z}\,d\Pi_{wy}.
$$
令 $\mathcal E$ 为 $Q_{B s_1}$ 不受削弱，按删圈保护 $p=\Pr(\mathcal E^c)\le C_B\Lambda^{-\gamma}$。由 Ginibre 逐份 $A'_0\le A_0$。于是 (6) 给
$$
 \begin{aligned}
       (1-p)A_0-Ca(s)
          &\le E[\mathbf1_{\mathcal E}A'_0]\\
          &\le U_T E\left[\mathbf1_{\mathcal E}
                     \frac1N\sum_{j=1}^{N}G'(w,f_{s_j})\right]\\
          &\le U_T \left[b(s)+\left(\frac{M(K)}N-\kappa\right)a(s)\right].
 \end{aligned}
$$
第二行应用于尺度 $s_1$，因 $\Lambda$ 是整数，其半径序列正是移去第一项后的列。外部振幅可以吸入边，外端共同因子另乘，断开时两侧为零。末行去掉保护条件，再对每个 $j\ge1$ 用 (6)。

将 $K$ 固定到 $M(K)/N\le\kappa/4$ 且 $p M(K)\le\kappa/4$。若 $U_T>4C/\kappa$，则对全部 $K\le s\le T$ 上式强制
$$
                    A_0/b(s)\le U_T(1-\kappa/(4 M(K))).
$$
所以 $U_T$ 受 $4C/\kappa$ 和 $s<K$ 的体积比上界控制，独立于 $T$。结合 $b(s)\le M(K)a(s)$（小尺度直接用体积比），即得 (2)。本推导仍需 (1) 沿某列成立，尚未排除更强的体均值集中。
