# 原场路的端点分配与删臂后的曲率

**有限图推导，待复核。** 接[磁词损失](reserve.md)、[单边剪切](shear.md)及[相邻比](interlace.md)。先按实际端点分配活跃标记和曲率损失，得到单点也可用的原图估计。再估计任意多枚同号腿到各个端组的联合涨落。结论适用于真硬柱，无需磁极限。

## 每个端点的两笔读数

在有限连通铁磁 XY 图上把所有非负纵场拆为任意多组
$h=\sum_i h^{(i)}\ne0$，允许支撑重叠。有序开路测度写成 $\mu_{ij}=\mu_{h^{(i)}h^{(j)},h}$，注意 $\mu_{ij}$ 包括两端在同组的路。在[剪切 (1)](shear.md#同一份实际路径表)中，按 $\prod_\gamma(1+tL_\gamma)$ 改权，独立标出每条开路，条件概率为 $tL_\gamma/(1+tL_\gamma)$。记期望为 $\mathbb E_t$。一条标记路贡献两枚场端，记第 $i$ 组得到的枚数为 $A_i$。同组路算两枚。记 $C_{ij}$ 为有序 $\mu_{ij}$ 的总质量，$C^0_{ij}(t)$ 为改权后仍**未标记**的有序路的期望条数，$D_{ij}=C_{ij}-C^0_{ij}(t)$，$d_i=\sum_j D_{ij}$。写 $m^\pm(t)$ 为[空背景的相邻比 (1)](interlace.md#相邻比的正测度)，$m=m^+(0)=m^-(0)$。则
$$
 \boxed{\begin{aligned}
  C^0_{ij}(t)&=\int R\,d\mu_{ij},\qquad
      R=\langle e^{tV}\rangle_{p,h}/\langle e^{tV}\rangle_h\in[0,1],\\
  d_i&=h^{(i)}\cdot(m-m^+(t)),\\
  a_i:=\mathbb E_t A_i
     &=\sum_j\int t L_\gamma R\,d\mu_{ij}
       =\tfrac12 h^{(i)}\cdot(m^-(t)-m^+(t)),\\
  a_i-d_i&=\left.\partial_{\log r}\log
                \langle e^{tV}\rangle_{h+(r-1)h^{(i)}}\right|_{r=1}
                      \ge 0 .
 \end{aligned}}                                                     \tag{1}
$$
$p$ 是抽去所选路后的余振幅，分子内 $V$ 亦带振幅。特别 $D$ 逐项非负，对所有端组同时有
$$
     \boxed{\quad
       \sum_j\int\min(1,tL_\gamma)\,d\mu_{ij}
                            \le d_i+a_i\le 2a_i .
     \quad}                                                         \tag{2}
$$

**推导。** 取一条有序路，未标记时其因子为一，标记时为 $tL_\gamma$，余图的同一剪切给 $R$。在 $m_x^+(t)$ 的分子中，额外一枚正腿只能接场。依[同号配对展开](../../../ising-to-o-n/work/xy-cft/amplitude/source.md#把二荷窗的矩带入正场)，揭示此路后恰留下 $R$。故 $\sum_j C^0_{ij}=h^{(i)}\cdot m^+(t)$。至于 $a_i-d_i$，对整份场端表计数，改权后的总期望减原期望就是 (1) 的对数微分。它也等于 $h^{(i)}\cdot((m^++m^-)/2-m)$，由逐项 Ginibre 比较非负。两式相加即得 $a_i$。用 $\min(1,l)\le 1-R+lR$ 得 (2)。

例如，若 $a_e=1$ 在一组截边上，$t=1$，从第 $i$ 组到所有必须越过这些边的组的曲率和至多为 $2a_i$。两端自身可再分片，此时读一片只付该片的 $a_i$。点标可先按[原图时间截断](reserve.md#横切与多次追加)对每个必经割集作相同处理。

按[每枚零点的预算 (2)](interlace.md#每枚零点的预算)，这两笔读数都有不依赖剂量的分配。对每枚不同倒根 $\lambda>0$，重数 $n(\lambda)$，令
$$
  \pi_{\lambda i}=\frac{1}{4n(\lambda)}\sum_x h^{(i)}_x
                               (A_{x\lambda}+B_{x\lambda}/\lambda),
 \qquad \rho_{\lambda i}=\frac{1}{2n(\lambda)}
                     \sum_x h_x^{(i)} A_{x\lambda} .
$$
则 $\pi_\lambda$ 为概率表，$0\le\rho_{\lambda i}\le 2\pi_{\lambda i}$，且
$$
        (a_i,d_i)=2\sum_\lambda n(\lambda)
            \frac{t\lambda}{1+t\lambda}\,
                      (\pi_{\lambda i},\rho_{\lambda i}).
$$
这里 $A_{x\lambda}$ 表相邻比的谱系数，和实际端数 $A_i$ 不同。这一分配只给均值，未宣称各枚标记的真实落点独立。

## 多枚同号腿的实际终点

先固定任意 $k\ge1$ 枚正腿 $P$。按[磁词实色配对](reserve.md#余图的归一化)抽出它们到场的全部臂，记 $A_i$ 为落在第 $i$ 组的臂数，$a_i=\mathbb E_P A_i$。在 (1) 的定义中此时不施剪切，改用 $R_P=C_h^p(P)/C_h(P)$ 定义
$$
      C^0_{ij}=\int R_P\,d\mu_{ij},\qquad D_{ij}=C_{ij}-C^0_{ij},
                           \qquad d_i=\sum_j D_{ij}.
$$
抽臂后余振幅记为 $\tilde p$，则 $C^0_{ij}=\mathbb E_P C^{\tilde p}_{ij}$。这里右侧采用余图上所有场路的期望，左侧先在原图选出一条场路、再展开所有臂，两次读的是同一份带标号配对。沿各端组作场导数同样得
$$
                   0\le d_i=a_i-\partial_{\log h^{(i)}}
                                       \log C_h(P)\le a_i ,
$$
微分指整组同步缩放。

对任意实表 $b$，记 $\bar b=\sum_i a_i b_i/k$。有
$$
 \boxed{\quad
 \mathcal D(b):=\tfrac12\sum_{i,j}D_{ij}(b_i-b_j)^2
 \ \le\ \operatorname{Var}_P\!\left(\sum_i b_i A_i\right)
 \ \le\ \mathcal D(b)+\sum_i a_i(b_i-\bar b)^2
 \ \le\ 3\sum_i a_i(b_i-\bar b)^2 .
 \quad}                                                             \tag{3}
$$
故选任一小组 $I$，落入该组的臂数方差至多 $3a_I(1-a_I/k)$，$a_I=\sum_{i\in I}a_i$。若只关心曲率损失，亦有 $\mathcal D(b)\le \frac12\sum_i d_i(\max b-\min b)^2$。

**证明。** 把所有场边接至同一自由点，按端组区分。加实流偏移 $s b_i$，方向选成正腿走到此组给 $e^{s b_i}$。令 $M_P(s)$ 与 $M_0(s)$ 分别为荷 $P$（总荷在自由点补平）与真空的端流母函数，各在零处归一。实色展开得
$$
           M_P(s)=\mathbb E_P\big[
                   e^{s\sum_i b_i A_i}M_{0,\tilde p}(s)\big].
$$
确实每条臂有上述一阶指数，余下场路两端在 $i,j$ 时收缩成 $\cosh(s(b_i-b_j))$。故
$$
   \left.(\log M_P-\log M_0)''\right|_0
              =\operatorname{Var}_P(\textstyle\sum_i b_i A_i)-\mathcal D(b).
                                                                    \tag{4}
$$
由[净流 Gram 比较 (3)](../current/gram.md#同一正型的三个读法)，左边非负。在该文取同一自由点上可区分的场边，平行边的重数分别展开即可。

另一方面，把 $M_P/M_0$ 沿任意加腿顺序写成 $k$ 个相邻比的乘积，每个在原点归一。对第 $l$ 步使用[相邻荷的压缩 (3)](../../../ising-to-o-n/work/xy-cft/pressure/adjacent.md#一枚外端的费用)。有概率表 $\nu_l$，其对数一阶导数为 $\nu_l b$，二阶导数至多为 $\operatorname{Var}_{\nu_l} b$。对每个 $b$，一阶导数求和为 $\sum a_i b_i$，故 $\sum_l\nu_l=a$。于是 (4) 左侧至多
$$
       \sum_l\operatorname{Var}_{\nu_l} b
                  \le\sum_i a_i (b_i-\bar b)^2 .
$$
最后 $\mathcal D(b)\le2\sum_i d_i(b_i-\bar b)^2$，得 (3)。

## 真中面及单点

设有一个反射交换两组端并固定中面每点。$V$ 的点标在中面上，边标两端也须在中面上。对 (1) 的剪切取 $S=(A_1-A_2)/2$，$T=C_{12}$，$T_{\rm u}=C^0_{12}(t)$，并令 $\mathcal N=\mathbb E_t[(A_1+A_2)/2]$。则
$$
 \boxed{\quad
   0\le T-T_{\rm u}\le\operatorname{Var}_t S
               \le T-T_{\rm u}+\mathcal N/2
               \le 3\mathcal N/2 .
 \quad}                                                             \tag{5}
$$
给定标记数 $j$ 及 $V^j$ 的单项式，剪开被标记的路，便是 $k=2j$ 枚正腿的实际终点分布。给定每张这样的表，反射令 $\mathbb E_P S=0$。取 $b=(1/2,-1/2)$ 在 (3) 求混合即可。最后 $2(T-T_{\rm u})\le d_1+d_2\le2\mathcal N$。若以相对虚角 $\pm s/2$ 读取剪切配分，零处对数二阶导数为 $T_{\rm u}+\operatorname{Var}_t S$，所以它在 $[T,T+\mathcal N/2]$ 内。对任意细分端组的反射奇表 $b$，同理 (3) 仍成立，只须将 $\bar b$ 置零并用 (1) 的 $a_i,D_{ij}$。

特别，若只有一枚中面点 $x$ 带权 $w_x$，则给定标记数 $j$ 后，**被标记的真正贯穿**的条件期望在
$$
       \left[\frac{j^2-3j/2}{2j-1},\ \frac{j^2}{2j-1}\right],
                                    \qquad j\ge1 .
$$
因为此时 $2j$ 枚正腿都在 $x$，其标号可任意交换。给定两端总数 $j+S,j-S$，原指定的 $j$ 对里跨组对数的条件均值恰为 $(j^2-S^2)/(2j-1)$。再用 (3)。在 $j=1$ 时[单点配偶 (6)](../../../ising-to-o-n/work/xy-cft/arm/pairing.md#两端分配)给出至少 $1/2$。因而无条件地，被标记的贯穿在改权律下的期望至少为 $\mathcal N/6$，与 $\mathcal N/2$ 的差的绝对值至多一。此处只放一个位置，多个不同位置的正腿不再可任意交换。也没有把改权后的贯穿期望当作原图的 $T$。
