# 逐层分配的磁腿与整个温区的撤场

研究推导，待复核。三维最近邻 XY，三向键强 $\mathbf J$ 可在正紧集里独立取值。正场取 $h X$，写 $F_h(x)=\langle s_0\cdot s_x\rangle_h$，$M_h=\langle X_0\rangle_h$，$m=M_{0+}$。有序与无序共用下列常数。令
$$
 D=M_h^2-M_k^2,\qquad a_i=F_h(e_i)-F_k(e_i),\qquad 0<k<h\le1 .
$$
则
$$
 \boxed{\qquad
       M_h^2(M_h-M_k)^4\le D^4/M_h^2
                        \le C\sum_{i=1}^3 a_i ,
       \qquad M_h-m\le C h^{1/33}.
       \qquad}                                                    \tag{1}
$$
对各向同性的所有正紧逆温区间，存在 $\epsilon>0$ 使
$$
                    \boxed{ M_h-m\le C h^{1/21+\epsilon} . }         \tag{2}
$$
这里 (1) 用的是两个正场。若将低场估计中的 $M_k^2$ 直接换成零，在有序侧将丢掉主要部分。

## 只需红外盒和

对 $l=k,h$ 写 $K_l=F_l-M_l^2$，由 Ginibre 对余弦的协方差及正弦两点非负，$K_l\ge0$。对任何边长 $n$ 的正方体 $B$，有
$$
                \sum_{x\in B} K_l(x)\le C n^2 .                  \tag{3}
$$
确实，先用有限周期的[梯度高斯支配](../../../ising-to-o-n/work/phase-diagram/chess.md)逐分量取二阶变分。三向不同只把乘子换成 $4\sum J_i\sin^2(p_i/2)$。非零频受 $C/|p|^2$ 控制，零频除体积后在每个固定正场趋零，由齐次场导数的体极限及场旋转即可。用边长 $2n$ 盒平均的卷积，原点附近的 $n$ 盒上权至少为 $c n^{-3}$，任意平移的二次型不超过不平移的值。后者至多 $C/n$，在 $|p|\le1/n$ 积分红外上界，在补集用 Parseval。因此得 (3)。

## 沿随机格路作比值差

令 $M=M_h$。可设 $D>0$，取 $n=\lceil A/D\rceil$，$A$ 固定充分大。从原点走 $n$ 步，每步只向一个正格轴。在 $r$ 步时位于 $v$，下一步向 $i$ 的概率取 $(v_i+1)/(r+3)$。归纳即知每层 $\{v\ge0:\sum_i v_i=r\}$ 均匀。再独立均匀地从 $\lceil n/2\rceil,\ldots,n$ 选终止步。终点 $Y$ 的逐点质量至多 $C n^{-3}$，从 $v$ 沿 $i$ 出发的步权 $w_{vi}$ 至多 $C/(1+|v|)^2$。由 (3)，
$$
      \mathbb E_{\rm 路}(K_h(Y)+K_k(Y))\le C/n\le D/8 .
$$
因此至少一半终点有 $F_h(Y)-F_k(Y)\ge D/2$ 且 $F_h(Y)\le 2M^2$。又 $F_k\le F_h$，所以
$$
       \frac{D}{8 M^2}
          \le 1-\mathbb E_{\rm 路} F_k(Y)/F_h(Y).
                                                                    \tag{4}
$$

对每个 $i$ 分别用[两组供体的 Gram 式 (5)](../../../ising-to-o-n/work/xy-threshold/donor.md)，两接收点取 $0,-e_i$。不仅有 $\|w\|^2=2a_i$，还有
$$
   \frac{F_k(v)}{F_h(v)}-\frac{F_k(v+e_i)}{F_h(v+e_i)}
      =\langle w,L_v\rangle,\qquad L_v=\frac{V_v}{F_h(v)F_h(v+e_i)} .
$$
在 $2\langle V_v,V_z\rangle$ 中舍去减项。其余四荷用[四腿配对上界](../../../ising-to-o-n/work/switch/identity.md#四个外腿)，先把正场接到共同鬼点。除以四个分母后每项只剩两只倒数，各至多 $M^{-2}$。于是
$$
 \langle L_v,L_z\rangle\le C M^{-4}F_k(v-z),\qquad
 \left\|\sum_v w_{vi} L_v\right\|^2
           \le C M^{-4}(n^2 M^2+n).
$$
最后一项中，对两个二进层 $1+|v|\asymp b\le d\asymp 1+|z|$，先将 $z$ 权换成 $C/d^2$，用 (3) 求和，再求 $v$ 得至多 $C b$。先加 $b$ 再加 $d$ 得 $C n$。这样不需要逐轴的调和级数。对 (4) 沿路相消，三组各作 Cauchy，因 $nM^2\ge1$ 得
$$
             D/M^2\le C (\textstyle\sum a_i)^{1/2} n/M ,
$$
即 (1) 中的第一组不等式。

记 $\Delta=M_h-M_{h/2}$。取 $k=h/2$，对总键能与总磁化作积分 Cauchy，用[正场键能方差 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md)给
$$
             \Delta^6\le M_h^2\Delta^4
                  \lesssim\sum a_i\lesssim h^{1/6}\Delta^{1/2}.
$$
先在有限体积积分再送体积即可。二进求和得 (1) 余式。

## 在临界图上分组

现令 $\mathbf J=(\beta,\beta,\beta)$。固定 $p>1$、$q<3/2$ 使临界自由二点在 $\beta_\chi$ 满足
$$
         c(1+|x|)^{-q}\le G_*(x)\le C(1+|x|)^{-p},
$$
分别见[逐点下界](../../../ising-to-o-n/work/xy-cft/axis/strict.md)及[严格上幂](../../../ising-to-o-n/work/large-charge/magneticpower.md)。先取 $\beta\ge\beta_\chi$。在 $h/2\le l\le h$ 时用
$$
       R=\left\lceil A\log(2/h)/M_h^2\right\rceil,
          \qquad M_h/2\le M_l\le M_h .
$$
这里用单点磁化除场不增。在 $\beta_\chi$ 本身作[保留自由二点的分组 (1)–(2)](color.md)，随后将未删键升到 $\beta$，Ginibre 保持每个指定终点的下界 $c R^{-q}$，组数仍至多 $C R^{3-p}\log(2R)$。因此[稀疏高斯长度 (1)–(2)](radius.md)的证明可用于当前 $\beta,l$。说明两处置换。

* 该文 (4) 将未条件化的点积盒平均上界换成 $M_l^2+C/R$，用本页 (3)。
* 该文 (5) 所需横向核的盒平均至多 $C/R$，因为逐点它不超过 $K_l$。故负指数矩给 $\exp(-c M_l^2 R)$，仍足以小于 $h^2/4$。固定 $h$ 后取体积极限，取 $A$ 足够大。

余下逐表的 Gram、长度的正关联、删去一枚记录的代价与分组求和不变。于是总键能的方差除以体积后，上极限至多 $C R^\nu\log(2R)$，$\nu=3-p+2q<5$。在有限体积先从 $h/2$ 到 $h$ 积分，固定 $h$ 可用前述一般图方差支配，再用此改进的上极限。因此
$$
    M_h^2\Delta^4\lesssim (h\Delta R^\nu\log(2R))^{1/2},
      \qquad
    \Delta^{11+2\nu}\lesssim h\log^{1+\nu}(2/h) .
$$
最后用了 $M_h\gtrsim h$。因 $11+2\nu<21$，二进求和给出 (2)。$\beta<\beta_\chi$ 时由 Ginibre 直接用 $\beta_\chi$ 处的场上界，那里 $m=0$。整个证明没有令磁化率起点与体磁化起点相等。
