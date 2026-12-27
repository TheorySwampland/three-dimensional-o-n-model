# 任意重数的实际速度在一步之内也有二阶精度

**条件推导，待复核。** 用[三次速度方程](../extended/history.md#结论)及[实际高度截断](../extended/truncate.md)。只在基点 $P$ 要求非磁物理荷的底能都不等于三。记 $b=\log B$，$D=D_*(t)$ 是未作对称化的三次根矩阵，$a=a(t)$，$u_*(t)$ 是序列的中心坐标，$v(t)$ 是它的补偿平均。中心维数 $r>0$ 任意。以下均在[晚期段内部](../extended/truncate.md#长度的次序)使用。

## 结论

有
$$
 \boxed{\begin{aligned}
         u_*(t)&=v(t)+O(a^2),\\
        (C^+(t+s))^{-1}u(t+s)
            &=w_t^+ e^{-sD_*(t)}v(t)
                       +O\big((1+|s|)^2e^{3\nu |s|}a^2\big),
                    \qquad |s|\le bN(t)/4 .
 \end{aligned}}                                                    \tag{1}
$$
$u(t)$ 是[实格梯度读数](../extended/history.md#不升高能带的精确恒等式)，$+$ 表去真空，$w_t=C(t)^{-1}p_0V_t$ 用[完整的中心同构](../copy/center.md#中间空间的矩阵恰由低能围道给出)。这推广了[标量分数步 (4)](../extended/triad.md#修正根及分数步)。不需要 $D$ 可对角化，也无需假定分数步矩阵彼此对易。

## 固定时刻的矩阵

记 $u_s=u_*(t+s)$，$\Lambda=e^{-bD}$。按[标量谱坐标及时间平均](../extended/history.md#标量谱坐标与时间平均)有
$$
       |u_s|\le C a,\qquad
          u_{s+b}=\Lambda u_s+O(a^2)
                              \qquad(0\le s\le (r+2)b).
$$
这里的 $D$ 在 $t$ 冻结，因 $D_*'=O(a)$，$a(t+s)\le e^{\nu|s|}a$。另有实矩阵 $\chi_s=\chi_s(t)$，$0\le s\le b$，满足
$$
    \chi_s=1+o(1),\qquad
       u_{q+s}=\chi_s u_q+O(a^2)
                       \quad(0\le q\le (r+1)b).                    \tag{2}
$$
具体地，[梯度递推 (5)](../extended/history.md#不升高能带的精确恒等式)的最后外行取 $e^{3s}G^+_{e^s R}$，作用于中心同构 $V_t^+$。取 $p_0V_t^+$ 的一份光滑有界左逆，即得 $\chi_s$，与[单重的构造](../extended/triad.md#修正根及分数步)相同。所用矩阵微分均为 $O(a)$，因此可把 $t+q$ 的各因子冻到 $t$，乘 $u_q$ 后只付 $O(a^2)$。在基点，外行的改倍率由三次层的传播恰好消去，故 $\chi_s\to1$ 对 $s$ 一致。

先走 $k$ 次整步再走 $s$，或反过来，得
$$
          (\chi_s\Lambda^k-\Lambda^k\chi_s)u_0=O(a^2)
                             \qquad(0\le k\le r-1).                \tag{3}
$$
任一 $T_q=e^{-qD}$，$0\le q\le 2b$，是 $\Lambda$ 的次数小于 $r$ 的多项式，系数有共同界。确实在一附近作 $z^{q/b}$ 的全纯演算，选包含 $\Lambda$ 谱的固定小圆。把 $(z-\Lambda)^{-1}$ 写为伴随矩阵除以特征多项式，分子按 Cayley–Hamilton 公式写成 $\Lambda$ 的前 $r$ 次幂，系数只用 $z$ 及特征多项式系数，分母在圆周上一致离零。积分即得所需表示。故 (3) 对 $\Lambda^k$ 换成 $T_q$ 也成立，仍**只作用在 $u_0$ 上**。

## 周期平均

置 $w(s)=u_s-T_su_0$，$0\le s\le 2b$，$M=\sup_{0\le s\le b}|w(s)|$。由 (2)–(3) 得
$$
       w(q+s)=\chi_s w(q)+T_q w(s)+O(a^2)
                               \qquad(0\le s,q\le b).
$$
又 $w(s+b)=\Lambda w(s)+O(a^2)$，因此令 $q+s$ 按周期 $b$ 取代表后，
$$
       |w((q+s)\bmod b)-w(q)-w(s)|
                       \le o(1) M + C a^2 .
$$
这里 $w(0)=0$，$w(b)=O(a^2)$。对 $q$ 作一次周期平均，得 $M\le o(1)M+C a^2$，可吸收第一项。补偿平均恰给 $v(t)=u_0+O(a^2)$。

最后在 $|s|\le bN(t)/4$ 用 $v'=-D_*v+O(a^2)$，按 $t$ 的 $D$ 变常数。取邻域使 $\|D_*\|\le\nu$，由 $D_*'=O(a)$ 得
$$
             v(t+s)=T_s v(t)
                    +O\big((1+|s|)^2 e^{3\nu|s|}a^2\big).
$$
去真空后的首项等于 $p_0 V_{t+s}^+u_*(t+s)+O(a(t+s)^2)$，$C^{-1},V$ 的导数均为 $O(a)$。代入便得 (1)。若 $t$ 及 $t+s$ 所用截断长度略异，仍在[截断余量](../extended/truncate.md#长度的次序)之内。
