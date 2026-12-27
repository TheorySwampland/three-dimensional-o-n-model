# 正交镜面的联合测试需要多大的密度尾

**研究推导，待复核。** 用[漏带 (1)](omit.md)和[两个正交镜面 (6)](../../../ising-to-o-n/work/xy-cft/twoleg/corner.md#有隙时允许联合测试)。三维最近邻自由 XY 在 $\beta_\chi$，不要求 W。继续写 $(t,x,z)$，$\Gamma=\{x=0\}$，$\rho$ 翻转 $x$。$P$ 为全格自由律，$q=b_I P$ 是在 $Q_{\lfloor n/4\rfloor}$ 内按 $\rho$ 对称删弱一批键 $I$ 的律，删弱乘子总是相对 $P$ 归一为均值一。

固定 $C>10$。$D$ 是在
$$
               Q_{\lfloor Cn\rfloor}\cap\{x\ge n,\ t\ge 9n\}
$$
内的任意另一批删弱，写 $q^{-D}=b_D q/q(b_D)$。要检验的是对于 $0\le H\le1$ 读 $Q_n$ 内任意真角，
$$
        \boxed{\qquad q(H)\longrightarrow0
                         \ \Longrightarrow\ q^{-D}(H)\longrightarrow0 .\qquad}      \tag{1}
$$
**本页只给 (1) 的必要障碍及充分条件，未证明 (1)。** 测试可以跨过 $\Gamma$，可以与 $I$ 交叠。两批改动及测试都可随格距变化。

## 只在完整镜面上用二阶

在 $q$ 给定 $\Gamma$ 后两侧独立且互为镜像。由于 $D$ 完全在开正侧，故在 $q^{-D}$ 给出同一整面后，

* 负侧的条件核仍是 $q$ 的核，且与正侧条件独立。
* 整面边缘的密度比 $B=E_q[b_D\mid s_\Gamma]/q(b_D)$ 满足
$$
              q(B^2)=\frac{P(b_I b_D\,\rho b_D)}
                             {P(b_I b_D)^2}\le C' .                \tag{2}
$$
确实这是镜面条件独立给出的等式。分母至少一，由 Ginibre 在同时删弱图上加回两批作用的混合对数增压非负。分子中的三处支撑互离，间距有固定正比例。用[分离改动 (2)](../../../ising-to-o-n/work/xy-cft/twoleg/pillar.md#分离改动的费用)两次，每次只把当前一处的增压与另一组作比较。费用与下面两项截断参数无关。

写 $Y_\pm$ 为开两侧的 $Q_n$ 真角。$H$ 可看成 $H(Y_+,Y_-,s_{\Gamma\cap Q_n})$。
取[漏带](omit.md)的固定 $u,L$，按 $j$ 定义
$$
    H_j(Y_+,Z_j)=\int H(Y_+,y,s_{\Gamma\cap Q_n})
                                \,q(Y_-\in dy\mid Z_j).
$$
这里用负侧按残留镜面单独积分。对真 $q$ 及 $q^{-D}$，都可先按整面给出的原负侧核积分 $H$。以 $e_j(s_\Gamma)$ 记原核与所用截短核的总变差，则
$$
 |q(H-H_j)|\le q(e_j),\qquad
 |q^{-D}(H-H_j)|\le q(B e_j)\le (2 C' q(e_j))^{1/2}.               \tag{3}
$$

## 固定间隙和逐次缩窄

取 $L=1/u$，$0<u<1/20$。在 $Y_+,Z_j$ 的联合记录上记
$$
        R_j=\frac{d(q^{-D})_{Y_+,Z_j}}{dq_{Y_+,Z_j}}.
$$
有
$$
        \lim_{M\to\infty}\limsup_n\sup_j q^{-D}(R_j>M)=0
                     \quad(u\text{ 固定}).                          \tag{4}
$$
事实上以 $t=j$ 为新的时间原点，在[有隙联合测试 (6)](../../../ising-to-o-n/work/xy-cft/twoleg/corner.md#有隙时允许联合测试)中，过去的读数含 $Y_+$ 和 $Z_j$ 在 $t<j$ 的部分，均在 $x\ge0$。未来读数为 $Z_j$ 余部，仅在 $x=0$。两侧沿时间的间隙分别至少 $un$。$D$ 在两镜正侧均有固定余量。缩放盒常数可以依赖 $L$，一切 $j$ 列都能用该式。用 $q(R_j>M)\le1/M$ 即得 (4)。

记[漏带 (1)](omit.md)的幂为 $a$，取任意 $0<b<a$。若存在 $q(H)\to0,\ q^{-D}(H)\ge v>0$，则同列上
$$
  \boxed{\quad
    \liminf_{u\downarrow0}\liminf_n E_j
                       q^{-D}\{R_j>u^{-b}\}\ \ge v .
                 \quad}                                            \tag{5}
$$
事实上由 (3) 对固定 $u$ 和任意 $M$ 有
$$
 q^{-D}(H)
    \le E_j q^{-D}\{R_j>M\}
       + M[q(H)+E_j q(e_j)]
       + (2C'E_j q(e_j))^{1/2}.
$$
先令 $n$ 趋无穷，再用 $M=u^{-b}$ 和漏带的幂上界。这证明 (5)。特别若只在任一列 $u\downarrow0$ 取得 $E_j D((q^{-D})_{Y_+,Z_j}\Vert q_{Y_+,Z_j})=o(\log(1/u))$ 的格距上极限，便有 (1)。由二元熵界即可，亦可只检验 (5) 的左端趋零。这里的 $R_j$ 已有定带的一致可积性，$q^{-D}$ 在整面上甚至有 (2)，但 (4) 本身没有要求的带宽依赖。

## 条件独立抽样中的零区

还有一项固定带宽下的要求。写 $\mu_z^\pm=q(Y_\pm\in\cdot\mid Z_j=z)$，在 $Z_j,Y_+,Y_-$ 上取律
$$
       \sigma_j=q_{Z_j}(dz)\mu_z^+(dy_+)\mu_z^-(dy_-),
       \qquad \tau_j=R_j\,\sigma_j,\qquad
       k_j=\frac{dq_{Z_j,Y_+,Y_-}}{d\sigma_j}.
$$
此时 $\tau_j(H)=q^{-D}(H_j)$。在 (5) 的反例列上，任何充分小的**固定** $u$ 都满足
$$
  \lim_{\delta\downarrow0}\liminf_n E_j\,
                  \sigma_j\{k_j<\delta\}>0 .                       \tag{6}
$$
确实由 (3) 有 $\liminf_n E_j\tau_j(H)\ge 3v/4$。按 (4) 固定 $M=M(u)$，使 $\tau_j\{R_j>M\}$ 的统一上极限小于 $v/4$，故 $\liminf_n E_j\sigma_j(H)\ge v/(2M)$。另一方面 $\sigma_j(H\mathbf1_{k_j\ge\delta})\le q(H)/\delta$。这一步只取固定 $\delta$，故有 (6)。而
$$
      E_j\|q_{Z_j,Y_+,Y_-}-\sigma_j\|_{\rm TV}\le 2 E_j q(e_j)
$$
由镜像及给整面后两核相乘得到。于是 (6) 的量也至多为 $C u^a$。可见要在 (3) 以后直接使用零概率传递，必须先排除**某个固定带宽**下条件积给真律零区的正质量，或控制 (4) 中的损失；漏带的绝对误差本身不够。

## 只需考虑远处同一象限

在[偏心六臂 (3)](../../../ising-to-o-n/work/xy-cft/mask/twin.md#单份图上的结论)取对称立方内洞。若其 $Q(E)$ 保持正下界而 $q(E)\to0$，则 (5)、(6) 一定可在本页的几何中实现，$H=\mathbf1_E$。这里 $x,t$ 依次取该文的第一、第二坐标。

事实上从该文选出 $D_n$，令 $D_n(l)=D_n+l(e_1+e_2)$。记
$$
              f_n(l)=P[b_I H b_{D_n(l)}] .
$$
在 $l=0$ 时此项保持正下界，因为归一化配分交比不小于一。由该文六片都在 $x+t\ge 3n/2$，而 $b_I H$ 支撑在 $x+t\le n$，故沿 $l/n$ 正向有共同的有界全纯延拓至 $\Re(l/n)>-c$。具体向起点后退 $\lfloor n/32\rfloor$ 个对角步取正转移的两端。两侧反射平方均值在把 $H$ 以上界一替代后由分离改动控制，故所用向量范数有界。沿面对角一个整步使层号增加二，用[正整数传播](../../../ising-to-o-n/work/xy-cft/smoothing/pair.md#正整数传播)对转移取复幂即可，$c$ 可略取小。若 $12n\le l\le13n$ 的值全趋零，正常族子列在该实区间恒零，矛盾于起点值。可逐 $n$ 选取该区间的最大点，其上两批改动的配分交比仍上下有界。移动后 $C=20$ 即足够，内洞支撑满足本页假设。此步只移动六片一次，无需在有洞图上假设平移不变。

所以对以上特殊的 $D$ 排除 (5) 或 (6) 已经给出此双切环在内记录上的反向比较。若还在[不动场的内洞](../../../ising-to-o-n/work/xy-cft/armmotion/outer.md)适用的尺度列上，结合[双切环 (1)](../../../ising-to-o-n/work/xy-cft/armmotion/annulus.md#固定比例的双切反向)证明中的两个同零集，可再得整个中间环相对全格的一致绝对连续。这里没有从这一条件性结论推出任意外角的控制。
