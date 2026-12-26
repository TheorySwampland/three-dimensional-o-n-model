# 从同一张自由环的无标记时间检验正场屏蔽

**条件推导，待复核。** 模型、单位和非零全格距磁极限 W、标准柱曲率界 H 同[逐窗加场](layer.md)。这里只用一张固定形状的有限自由环检验，不需对任意弱端预先假定命中比较。反向证明还给任意弱端的相对伸展指数下尾。

## 一份没有中间场的路

在 $\mathcal L_R=Q_{8R}\setminus Q_{\lfloor R/8\rfloor}$ 上记
$$
    A=Q_{5R}\setminus Q_{3R},\qquad I_R=\mathcal L_R\cap Q_R,
    \qquad B_R=\partial Q_{8R},\qquad
    u=b\mathbf1_{I_R},\quad v=b\mathbf1_{B_R},\quad b>0 .
$$
令 $\mu^{R,b}$ 为场 $h=u+v$ 下从 $u$ 至 $v$ 的真实横向路，质量为 $K_h(u,v)$，$T_A$ 为其中间带实际时间。**两端有场，带内无场。** 不按路径长度或访问某点加权，也不除以总质量。定义
$$
      E(t)=\limsup_{R\to\infty}\limsup_{b\to\infty}
                       \mu^{R,b}\{T_A\le t\Gamma_R\}.
$$
则
$$
 \boxed{\qquad
    \mathrm U
    \quad\Longleftrightarrow\quad
        \lim_{t\downarrow0} E(t)=0 .
       \qquad}                                                     \tag{1}
$$
还可以先对一切有限 $b>0$ 取上确界，得到等价条件。此判据只排除零点原子，不要求给出幂次。$K_h(u,v)$ 由 H 一致有界，故右侧也等价于 $T_A/\Gamma_R$ 的未归一分布在上述两次极限的任一弱聚点都无零原子，可把分布放在紧空间 $[0,\infty]$ 上。确实闭区间 $[0,t]$ 和相对开区间 $[0,2t)$ 分别给两向判断，亦可直接用连续截断。

## 从短路到正场

取 $N$ 足够大，$r=\lfloor R/N\rfloor$，$w=H_r\mathbf1_{Q_{6R}\setminus Q_{2R}}$，记 $\mu_w$ 为原来两端在 $h+w$ 场下的横向路。按[逐路的增场因子](layer.md#在一层内逐窗加场)有 $d\mu_w\le d\mu^{R,b}$。另一方面，[中间正场的实际总时间 (1)](../axis/transit.md#一次-ward-求和)给
$$
                   \int T_A\,d\mu_w \le C\Gamma_r a_R/a_r .
$$
该文只要求中间环内部完整，内洞和外部可补孤立点、将相应普通边取零。$u,v$ 的大小不进常数。因此
$$
       K_{h+w}(u,v)
          \le \mu^{R,b}\{T_A\le t\Gamma_R\}
                  +\frac{C\Gamma_r a_R}{t\Gamma_R a_r}.             \tag{2}
$$
用[正背景的混合压强 (2)](../risk/background.md)再取两端硬极限，记 $F_R$ 为 U 中的混合对数密度，由两尺度正规变化得到
$$
       \limsup_{R\to\infty} F_R(w)
             \le C E(t)+ C t^{-1}N^{-(3-D_2+\Delta)} .
$$
先选 $t$ 再选 $N$。因 $H_r/H_R\to N^{3-\Delta}$，即得 U。

还可只问**有中间场的贯穿**。例如任取 $0\le\alpha<\Delta$。若每个 $\epsilon>0$ 都能取任意大的固定 $N$，使所有充分大的 $R$ 及随后所有充分大的 $b$ 满足
$$
 K_{h+w}(u,v)\ge\epsilon
   \quad\Longrightarrow\quad
   \frac{\int T_A\,d\mu_w}{\Gamma_r K_{h+w}(u,v)}
                          \ge c_\epsilon N^{-\alpha},              \tag{3}
$$
则上引总时间上界在这些 $N$ 上排除前件，仍得 U。$c_\epsilon>0$ 与 $N$ 无关。由[指数屏蔽 (2)、(3)](layer.md#条件和结论)，U 也使 (3) 的前件在大倍率时自动消失。

## 反向的相对时间估计

考虑任意有限原格删弱图，$A$ 保留原格、内部格边和单位振幅。$x,y$ 为分居 $Q_{3R}$ 内及 $Q_{5R}$ 外的任意非负端权，强度可任意小。$\mu_h$ 是从 $x$ 至 $y$ 的真实横向路，纵场 $h\ge0$ 在 $A$ 中逐点至多 $H_r$，外面任意。$h$ 与两端权不必有关。记 $\Lambda_L(r)$ 为[无场命中常数 (1)](layer.md#条件和结论)。对 $r$ 充分大且 $R\ge C_0 r$，有
$$
  \boxed{\qquad
     \int e^{-T_A/\Gamma_r}\,d\mu_h
          \le \exp\!\left(-\frac{cR}{r\Lambda_L(r)}\right)
                                               \mu_h(1).
        \qquad}                                                    \tag{4}
$$
结论也适用于 $h=0$ 的普通桥，此时可同时把两侧乘二。下文按层选一组互离位置，时间指数每次只加在这些位置。由此不必恢复某一窗近处已经加过的衰减，右侧保留的是本图、本场的真实总质量。

## 已有远处的时间指数

在 $J=Q_r(c)$ 及 $Q=Q_{10r}(c)$ 外，取 $B=Q_{ar}(c)$，$a\ge L$ 固定充分大，使 $B$ 包含[双弱端截断矩 (2)](../wire/pair.md#结论)对 $Q$ 所需的邻域。再取大常数 $a'\ge 8a$，使[删圈保护 (3)](../fractal/protect.md#先读一条普通桥)对 $B$ 与 $Q_{a'r}(c)^c$ 可用。要求 $Q_{a'r}(c)\subset A$。令 $V=\sum_i d_i T_i$，$d_i\ge0$ 预定，支在 $Q_{a'r}(c)$ 外。记
$$
      d\nu=e^{-V}d\mu_h,\qquad Z_Q=T_Q/\Gamma_r .
$$
则
$$
         \nu\{\gamma\cap J\ne\varnothing\}
              \le C\Lambda_L(r)\int (1-e^{-Z_Q})\,d\nu.             \tag{5}
$$

先对读数 $e^{-V}F$ 用[完整格块的场路保护 (4)](layer.md#只在受保护的零场图用命中比较)，只在保护 $B$ 的记录上得到零场删弱图，$B$ 内仍完整。此后才在每一张这样的零场图上用删圈保护，把 $e^{-V}$ 移到 $B$ 外的进一步删弱上。具体地，用 $\mathcal I(F)$ 表第一次对场路取平均、第二次对删圈取平均，两次都保留各自的保护指示，最后在所得零场图上对横向路读 $F$ 的未归一积分。则
$$
          (\delta/2)\int F\,d\nu\le \mathcal I(F)\le\int F\,d\nu .
$$
$\delta$ 只依赖几何和 W、H。两种保护都允许读步列和实际时间，删圈式的复单位两侧同时改成单分量即可。每份最终图仍在 $B$ 完整。因此用无场的命中比较，再用双弱端截断矩，得
$$
          \mathcal I(\mathbf1_{\{\gamma\cap J\ne\varnothing\}})
             \le \Lambda_L(r)\mathcal I(Z_Q)
             \le C\Lambda_L(r)\mathcal I(1-e^{-Z_Q}).
$$
其中用 $\Gamma_{20r+1}\asymp\Gamma_r$ 及 $1-e^{-z}\asymp\min(1,z)$。这证明 (5)，允许命中率和真实总质量都很小。

## 每一层只加一种颜色

在 $7R/2$ 到 $9R/2$ 间取 $m\ge c_0 R/r$ 层，层距 $Kr$，$K>10a'+100$ 固定整数。按[逐窗加场的几何](layer.md#在一层内逐窗加场)，每层取中心 $c\in r\mathbb Z^3$ 且 $J$ 碰到该层的所有目标。按 $c/r$ 的三坐标模 $K$ 分成 $D=K^3$ 色。同层同色的两座窗，以及不同层的任意两座窗，任一座的 $Q$ 都与另一座的 $Q_{a'r}$ 不交。取 $C_0$ 足够大确保全部大盒在 $A$ 内。

从 $\nu=\mu_h$ 开始。每层开始时记当前总质量为 $M$。所有路都要过这一层，故可选一个颜色，使至少命中它的一座 $J$ 的质量不小于 $M/D$。依次对这个颜色的全部窗乘 $e^{-Z_Q}$。选色只依赖加权测度，固定选择后对整份测度作同一改权。于是每次乘以前，所有以前的指数项都符合 (5) 的远处要求。

若该层总质量已下降 $M/(2D)$，便取得固定比例。否则在层末至少命中上述颜色一座 $J$ 的质量仍不小于 $M/(2D)$，因为给任意事件造成的损失不超过总损失。按 (5) 逐窗计下降量，右侧积分恰是该窗损失，每窗命中在层末只会更小，故合计至少下降
$$
                      \frac{M}{2CD\Lambda_L(r)} .
$$
两种情形都使该层乘上至多 $1-c_1/\Lambda_L(r)$。全部所用 $Q$ 不交，最后将时间指数补至整个 $A$，得到 (4)。

## 无原子与速率

在 U 下，按[等价关系 (3)](layer.md#固定剂量和反向)取统一 $\Lambda_L$。在 (4) 中 $r=\lfloor R/N\rfloor$，$N$ 先固定。对第一节的 $\mu^{R,b}$，由 H 得 $\mu^{R,b}(1)\le C$。于是
$$
           \limsup_{R\to\infty}\sup_{b>0}
                    \mu^{R,b}\{T_A\le t\Gamma_R\}
              \le C\exp\!\left(t N^{3-D_2}-cN\right).
$$
取 $N$ 为 $c' t^{-1/(2-D_2)}$ 的整数部分，$c'$ 足够小，得到 $C\exp(-c'' t^{-1/(2-D_2)})$，证完 (1)。同样的估计在 (4) 中除以非零真实质量后，对所有允许的无中间场弱端一致。

这里可容许的次幂损失是关于**两尺度倍率**的。例如在 (4) 的证明中，若用来证明 (5) 的命中常数仅对实际生成的两次保护平均成立，且随 $N=R/r$ 为 $o(N)$，一致于充分大的 $R$，则仍能先固定 $N$ 送 $R$，再送 $t\downarrow0$ 和 $N\to\infty$，得到 (1)。只知道 $\Lambda_L(r)=r^{o(1)}$，或只给 $(\log r)^C$，不能在该次序中代入 $o(N)$。一般的无标记时间检验仍待证明。
