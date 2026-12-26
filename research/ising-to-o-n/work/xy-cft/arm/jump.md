# 以另一张余图的根闭迹估计大跳速率

**研究推导，待复核。** 取[窄管](corridor.md)的三维临界零场自由 XY、非零全格距极限与标准柱曲率界。下文保留一个格块内的**全部时钟**。只对给定测试有较大影响的跳动可能被拒绝。把决定影响所用的图与抽取根闭迹所用的图分开，才能在先读一份实际标记桥后使用同一估计。

## 测试

固定有限自由子图，可以预先任意减边。$q$ 是当前平方振幅，$p$ 是另一张平方振幅表，$0\le p\le q\le1$。对任意非负测试 $F$ 写
$$
            \mathcal R_{B,p}(F)
               =\frac1{\Gamma_s}\sum_{z\in B}
                       \int F(U)\,d\mu^p_{zz},
$$
其中 $B$ 为边长 $s$ 的格块，$U$ 为根闭迹实际时间。$J$ 取下列两类二点读数之一，$h\ge1$。

* $J(q)$ 是 $G_q(x,y)/g_h$ 在任意一份预定概率下的平均，支在 $c h\le |x-y|\le C h$，$c,C$ 固定。包括给定的一对点。
* $J(q)=G_q(f,f)/g_h$，$f$ 是边长 $h$ 的一座体窗的均匀概率。

记 $D_J(q,U)=J(q)-J(q-U)\ge0$。取
$$
        1<\sigma<\min(2\Delta,3-D_2,2\theta),\qquad
              0<\nu<D_2 ,
$$
$\theta$ 为[小接线的严格幂](../smoothing/pin.md)中指数。对 $0<\eta\le1$，有固定常数 $C_1,P$ 使
$$
 \boxed{\quad
   \mathcal R_{B,p}(\mathbf1_{D_J(q,U)>\eta})+
                  \mathcal R_{B,q}(D_J(q,U))
      \le C_1\eta^{-P}
        \begin{cases}
             (h/s)^\sigma,& h\le s,\\
             F^P(s/h)^\nu,& h\ge s .
        \end{cases}
 \quad}                                                             \tag{1}
$$
第二行另要求两端所有位置离 $B$ 均至少为 $h/F$，$F\ge1$。第一行无需距离条件。等距时只用第一行也可。

## 同图的一阶损失

先取 $p=q$，用[时间衰减的生成元](damping.md#有场的随机削弱)。对一对点，第二项恰为
$$
        \frac1{2g_h\Gamma_s}
                    \sum_{z\in B} C_q(2z-x-y).
$$
由[一枚远腿 (2)](../drift/occupation.md#本地数据)及正规变化，每项分子至多 $C g_d b_l$，$d,l$ 为 $z$ 到两端距离的较大、较小者，下截到一。若 $h\le s$，在分离两端的 $O(h)$ 近区，求和至多 $C g_h\Gamma_h$。若体窗自配，先作两端平均，用 $g_d b_l\le g_{|z-x|} b_{|z-y|}+g_{|z-y|} b_{|z-x|}$，各自的平均至多 $C g_h,C b_h$，仍有此界。

较远的 $h\lesssim d\lesssim s$ 各二进壳至多付 $C g_d\Gamma_d$，$d\gg s$ 的全部点至多付 $C g_s\Gamma_s$。由 $g_d/g_h\lesssim(h/d)^{2\Delta-\epsilon}$ 和 $\Gamma_d/\Gamma_s\lesssim(d/s)^{3-D_2-\epsilon}$，求和除回即得第一行。$h\ge s$ 且满足距离条件时，
$g_d b_l\le C F^P g_h b_h$，于是用 $b_h/b_s\lesssim(s/h)^\nu$ 得第二行。用到的历史比较在[二荷指数](../pole/harmonic.md)和[磁极限](../normalization.md)下均由正规变化给出。

## 影响一对端点所需的半径

只对一对 $|x-y|\asymp h$ 的点计算第一项。若跃迁 $U$ 使二点下降超过 $\eta g_h$，则根路支撑必与 $x+Q_{C\eta^{-P}h}$ 相交。否则所有从 $x$ 到 $y$ 留在该盒深处的步列在改图后权不减，所损至多为触及距 $x$ 为 $C\eta^{-P}h/2$ 的盒界的质量。由[触面 (5)](../endpoint/outlet.md#三项基本比较)及[全正界](../crown.md)，它至多为 $C' g_{\lfloor C\eta^{-P}h/4\rfloor}$。取 $C,P$ 充分大就不超过 $\eta g_h$。以下各处 $C,P$ 可增大。

另一方面，设 $z$ 是根，$r=1\vee\min(|z-x|,|z-y|,h)$。则根路的半径加一至少为
$$
                       c\eta^P h(r/h)^{3/2}.                        \tag{2}
$$
若根路全在 $z+Q_a$，$1\le a\le c_1 r$，$c_1$ 足够小，则损失至多为 $x\to y$ 触此盒的质量。同样用触面，以上界给两端到该硬盒的一荷乘积。距中心 $D\ge 8a$ 的一荷至多为 $C\sqrt{g_D}(a/D)^\theta$，由[根闭迹触小盒 (1)](corridor.md#根闭迹触一座小盒)证明中的条件化把两处二荷都换成一荷。故损失与 $g_h$ 之比至多
$$
    C\sqrt{g_r/g_h}\,(a/r)^\theta(a/h)^\theta
       \le C_2 (h/r)^{\Delta+\epsilon}
                        (a/r)^\theta(a/h)^\theta .
$$
对 $a\le c\eta^P h(r/h)^{3/2}$，右侧至多 $C_2 c^{2\theta}\eta^{2\theta P}(r/h)^{2\theta-\Delta-\epsilon}$，可令它不超过 $\eta$。于是有 (2)，小于一的门槛自动处理。

## 对根求和

现在根路可在任意 $p\le q$ 中抽。先取 $h\le s$。对距 $x$ 至多 $C'\eta^{-P}h$ 的根，按 $r$ 分壳，用 (2) 及[任意图的根路半径上界](corridor.md#根闭迹触一座小盒)。不计 $\Gamma_s$ 分母，总费用至多
$$
    C\eta^{-P'}\sum_{r\le h} r^3 b_h
                         (h/r)^{3(D_2+\epsilon)/2}
                         \lesssim \eta^{-P'}\Gamma_h .
$$
这里 $r$ 取二进档，最末档可能多 $C\eta^{-P'}$ 个同体积格块，已计入。若 (2) 所给半径有界，用根路总质量至多一，同一式仍然成立。收敛只需 $D_2<2$。较远的根按 $d=|z-x|$ 分壳，取 $C'$ 使 (1) 所引小盒命中界适用于必触的 $x+Q_{C\eta^{-P}h}$，于是费用至多
$$
   C\eta^{-P'}\sum_{d\ge h} (d\wedge s)^3 b_d(h/d)^{2\theta}
               \lesssim \eta^{-P'}\Gamma_s(h/s)^\sigma .
$$
前后合并给第一行。$h\ge s$ 且两端距 $B$ 至少 $h/F$ 时，由 (2) 逐根上界为 $C\eta^{-P'}F^{P'} b_h$，直接求和给第二行。

最后，分离两端任意平均时，单对损失至多 $C g_h$，故平均损失超过 $\eta g_h$ 必有 $c\eta$ 比例的点对超过 $\eta g_h/2$。对点对平均后再乘 $C/\eta$ 即可。对体窗自配，取 $\alpha\in(2\Delta,3)$，$|x-y|\le u h$ 的全部点对在 $g_h$ 单位下至多付 $C u^{3-\alpha}$，这里先取 $uh\ge1$。故可去掉 $u=c\eta^P$ 内的近对，余下按二进距离 $l$ 分档，$u h\lesssim l\lesssim h$。每个归一因子 $g_l/g_h$ 及档数至多是 $C\eta^{-C}$，在某一档平均损失至少为 $c\eta^C g_l$ 才可能超过门槛。
把 $h$ 换成该 $l$ 使用分离两端式，最多再付 $C\eta^{-C}$，包括 $l<s<h$ 的情况。

当 $uh<1$ 时 $h\lesssim\eta^{-C}$。不同点对仍逐档适用。对同点 $x$，损失就是 $U_x$，在 $h\le s$ 时由
$$
 \frac1{\Gamma_s}\sum_{z\in B}\int U_x\,d\mu^p_{zz}
     \le \frac{C}{\Gamma_s}\sum_{d\le 4s}d^3 b_d^2
     \le C_\epsilon s^{-D_2+\epsilon}
$$
及 Markov 处理。此处按二进壳求和，$B$ 不邻近 $x$ 时可用点数及位置单调性，末步用 $D_2\le 3/2$。因 $\sigma<2\Delta<D_2$，这已足够。$s\le h\lesssim\eta^{-C}$ 时总速率 $1/b_s$ 本身也只有 $\eta^{-1}$ 的固定次幂，故 (1) 证毕。
