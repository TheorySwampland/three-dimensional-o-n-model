# 有序三访的平面读数与同点闭合

**研究推导，待复核。** 沿用[三阶矩阵的有序二访](../frame/ordered.md)，有限零场铁磁球面，固定有限整数 $N\ge3$。先允许每点平方半径为 $q_i>0$，所有自旋已含实际半径，$z_i=s_i^1+\mathrm i s_i^2$。记
$$
        d=1-2/N,\qquad D_i=|z_i|^2-2q_i/N .
$$
$u,v$ 是两份实端窗，可有符号。按从 $u$ 到 $v$ 的普通桥 $\mu_{uv}$ 读时间。以下不用 W。

## 三次切开

用 $\{i,j,k\}$ 表三枚**编号**标记，允许在格点上任意重合，也可碰到桥端。记
$$
 \begin{aligned}
      m_{ijk}
       &=\int d\mu_{uv}
          \int_{t_1<t_2<t_3}
          \mathbf1_{\{I_{t_1}=i,I_{t_2}=j,I_{t_3}=k\}}\,d^3t\\
       &=R(u,i;i,j;j,k;k,v),\\
      S_j&=m_{ijk}+m_{kji},\qquad S=S_i+S_j+S_k,\\
      R_i&=R(u,i;i,v;j,k;j,k)
         =\tfrac12\int T_i\,\langle z_j^2\bar z_k^2\rangle_{q-T}
                        \,d\mu_{uv}.
 \end{aligned}
$$
$R$ 表指定配对的[共表质量](../traceaxis/active.md#普通链的绝对时间)，一条桥的单位是 $\langle z_u\bar z_v\rangle$。特别 $S$ 是三份占时乘积的积分。同一停留中切 $a$ 次时，给定顺序要把停留时长 $t$ 分为 $a+1$ 段，单纯形给 $t^a/a!$。这也说明同一格点重复出现不能直接抹掉一个标记。

取以下平面读数，
$$
 \begin{aligned}
    A_i&=\tfrac18\langle z_u z_v z_i^2\bar z_j^2\bar z_k^2\rangle,\\
    B_i&=(2d)^{-1}\langle z_u z_v\bar z_i^2 D_j D_k\rangle,\\
    C_{ij}&=(4d)^{-1}
       \langle(\bar z_u z_v-\bar z_v z_u)z_i^2\bar z_j^2 D_k\rangle .
 \end{aligned}
$$
分母 $d$ 严格正。则
$$
 \boxed{\begin{aligned}
        A_i&=S_i+(R_j+R_k)/2,\qquad B_i=dS+R_i,\\
        m_{ijk}-m_{kji}&=(C_{ij}+C_{jk})/2 .
 \end{aligned}}                                                     \tag{1}
$$
因而当 $N\ge4$，
$$
 \boxed{\begin{aligned}
        S&=\frac{\sum_i(A_i-B_i)}{1-3d},\\
        m_{ijk}
          &=\tfrac12\left(A_j-\frac{B_i+B_k}2+dS\right)
                               +\frac{C_{ij}+C_{jk}}4 .
 \end{aligned}}                                                     \tag{2}
$$
求和遍历三枚标记。对 $N=3$，(2) 次行仍成立，首行的分子和分母都为零。此时各个次序的差已全部确定，待定量只是一份公共的平移。

为证 (1)，取[对称张量切口 (1)](../tensor/cut.md#原格点恒等式)，用三枚无迹矩阵
$$
  Z=(e_1+\mathrm i e_2)(e_1+\mathrm i e_2)^{\mathsf T},
       \qquad \bar Z,\qquad
  P=e_1e_1^{\mathsf T}+e_2e_2^{\mathsf T}-(2/N)I .
$$
每枚切口压掉时两种腿号抵消新增的 $1/2$。同一位置的编号也按上面的有序单纯形处理，未上开放链的标记全部留在真实余图中。这直接扩展了[二处同点的计数](../frame/ordered.md#单位球面两次插入)。余图内若只余一枚无迹矩阵则为零，若余两枚 $L,M$ 在 $j,k$，给
$\operatorname{tr}(LM)\langle z_j^2\bar z_k^2\rangle_{q-T}/4$，同点也成立。

在 $A_i$，两端同取 $(e_1+\mathrm i e_2)/\sqrt2$。三枚上链只有 $Z$ 居中的两项，系数八。只上一枚时取 $j$ 或 $k$，开路系数二，再用 $\operatorname{tr}(Z\bar Z)=4$。在 $B_i$，$P$ 在平面内乘 $d$，故六序系数均为 $2d^2$。只上一枚时必须取 $i$，用 $\operatorname{tr}P^2=2d$。两式均没有三枚全留在余图的项，因为两磁端的双线性内积为零。

在 $C_{ij}$，一枚或零枚上链的部分都关于 $u,v$ 对称。第一份的三枚上链时，只须 $i$ 早于 $j$，均给 $4d$。第二份恰好反序。因此 $C_{ij}$ 是 $i$ 在 $j$ 前的三序和减去其余三序和。加上 $C_{jk}$ 后只留下两倍的 $m_{ijk}-m_{kji}$。这证明 (1)，消去三个 $R_i$ 得 (2)。

## 不用额外随机路径的重复位置

当 $N=3$，以下任一情形都能从 (1) 补回 $S$。

* $i,j$ 同点。共表只看端对，有 $m_{ikj}=m_{jki}=R_i=R_j$。于是
  $$
                     3d S=3B_i-A_k .
  $$
  三枚同点时也可用，所得每个次序为 $S/6$。
* $u$ 是 $i$ 处一枚点端。$m_{jik}$ 的四段为 $ij,ji,ik,kv$，故 $m_{jik}=R_k$。于是
  $$
                6d S=5B_k+B_j-2A_i-C_{ji}-C_{ik}.
  $$
  真终点重合时倒读即可。

这里两枚相同位置的互换仍然计为两个次序。特别对任意 $N\ge3$，把第一种情形的另一个标记 $k$ 取遍全图，并把端点及 $k$ 取任意实线性组合，就能在一张四阶表里比较同一格点两访之间的实际时间与其前后的时间。

## 一条附加桥补回三分量

在任何当前表 $p$ 固定 $i$，给四枚编号实端窗 $a,b,c,e$，记
$$
        L_{ab}=R_p(i,a;i,b;c,e)
$$
及其余五对，始终用另外两枚端窗直接相接。置
$$
  F_a=\tfrac12\langle z_i^2 z_a\bar z_b\bar z_c\bar z_e\rangle_p,\qquad
  G_{ab}=d^{-1}\langle D_i z_a z_b\bar z_c\bar z_e\rangle_p ,
$$
其中 $D_i$ 内半径用 $p_i$。则
$$
   F_a=L_{bc}+L_{be}+L_{ce},\qquad
   G_{ab}=L_{ac}+L_{ae}+L_{bc}+L_{be}.
$$
第一式把 $a$ 的搭档逐枚分开，第二式把 $D_i$ 放在两条异号连线之一，留在余图为零。故
$$
 \boxed{\qquad L_{ab}=(F_c+F_e-G_{ab})/2 .\qquad}                  \tag{3}
$$
在 $q$ 图先读一条未归一 $j\to k$ 普通桥，保留其终表 $p=q-T$，以 $a,b,c,e=u,v,j,k$ 使用 (3)。按[指定配对的读取次序](../traceaxis/active.md#普通链的绝对时间)，
$$
                R_i=\int L_{uv}\,d\mu_{jk},\qquad
                      S=(B_i-R_i)/d .
$$
所以即使在三分量、三点和两端互异时，一次额外的真实桥加上其末图的三阶读数已经足够。该桥不依赖 $u,v$，被积量可在全部可能的 $u,v$ 上同时读取。这个实现没有把附加桥隐去。

## 同一阶矩阵律的低次读数

为明确 (1)–(3) 使用的资料，记 $h>0$ 为给定总窗，
$H_r=\langle|z_h|^{2r}\rangle$。取[两份行列式](../../../../phase-diagram/work/inequality/frame.md#结论)的 $r$ 阶归一矩阵 $M_i$，$\sum_i M_i=I$，$U(p)=\sum_i p_i M_i/h_i$。所需平衡荷矩的两侧各有 $r$ 枚标签时，直接极化
$$
            H_r\,\mathbb E\det U(p)\det U(q')
$$
即可，$q'$ 为第二份端窗。$D$ 展开后的常数项要降一阶或两阶，仍可在同一个样本上计算。

具体地，在 $N=3,4,6$ 的单位方向上分别采用四元数、复数、实数的[共同压缩律](../../../../phase-diagram/work/inequality/compress.md#同一压缩关系)。其它 $N$ 先冻结前三轴外的分量，用四元数。记保留球面块的实际半径为 $a_i$，未冻结时就是 $\sqrt{q_i}$。在该块的单位方向图上取总窗一的矩阵 $M_i^0$，令
$$
     Z=\sum h_i a_i M_i^0,\qquad
                 M_i=h_i a_i Z^{-1/2} M_i^0 Z^{-1/2}.
$$
按[二访换窗](../frame/ordered.md#一般分量及更换总窗)，用条件单位方向的总窗一的 $2r$ 次矩乘 $(\det Z)^2/H_r$ 作联合重权，记录 $a_i$。固定任一位置 $o$，给定该样本后，取协方差 $M_o/(h_o a_o)$ 的标准化域高斯 $w$，令 $M^\perp$ 为所有 $M_i$ 压到 $w^\perp$ 的表。则对于连续有界测试，
$$
 H_{r-1}\mathbb E_{r-1}\Psi(M,a)
       =\frac{H_r}{r^2}\mathbb E_r
                  \mathbb E_w[|w|^4\Psi(M^\perp,a)] .               \tag{4}
$$
测试取共同变基不变，或给压缩后独立取均匀基。

确实原压缩常数按这里 $z$ 的单位为 $r^2 H_{r-1}^0/H_r^0$，上标零表示给定单位方向图且总窗为一。以 $w_0$ 表原协方差 $M_o^0$ 的向量，取 $w=Z^{-1/2}w_0$。则
$$
        |w_0|^2\det(Z|_{w_0^\perp})
                       =\det Z\, |w|^2 .
$$
这是沿 $w_0$ 的秩一扰动取一次系数。先压再归一与先归一再压得到的全表相差一个共同酉变换，因为 $Z^{-1/2}$ 把 $w^\perp$ 双射到 $w_0^\perp$，并把 $Z$ 的内积拉成标准内积。因此原压缩式两侧作上述重权恰为 (4)。单位方向图可用[严格正定版本](../../../../phase-diagram/work/anisotropy/nonnull.md#结论)，但这里无需矩阵逆矩或[锚点高斯行](../../../../phase-diagram/work/anisotropy/wishart.md#一个随机算子族)的额外极限。冻结时可在有限混合上先用公式，令混合测度趋于原半径律。若 $a_o$ 很小，先截在 $a_o\ge\epsilon$，再按 (4) 左端的条件标准矩去掉截断，因为未重权的实际 $H_{r-1}$ 被固定常数支配且 $a_o>0$ 几乎处处。

故 (1)、(2) 用四阶样本及所含压缩，(3) 用三阶样本及一次压缩。若有冻结，(1) 的 $D_i$ 必须仍用原来 $N$ 和 $q_i$ 展开后再代入，不能用三轴条件图的中心化取代。任意总窗有零时可由严格正总窗下降取限，只在有限图的读数上宣称收敛。
