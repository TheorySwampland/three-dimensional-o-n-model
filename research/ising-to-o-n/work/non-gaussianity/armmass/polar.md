# 在两个切口处各留两枚变量

**有限图推导，待复核。** 用[三枚零向量](triangle.md#三圈的比较)的有限图条件和记号。至少三根空轴，余轴可带实线性场。固定非负窗 $i,k,w,p$，令
$$
       H_{ik}(w,p)=\langle z_i z_k\bar z_w\bar z_p\rangle .
$$
记 $\pi_{w i k p}$ 为三条指定普通桥 $wi,ik,kp$ 的共同质量，$i,k$ 各有两枚标签，起终点各有一枚。每枚标签各按自己的窗线性求和。则
$$
 \boxed{\begin{aligned}
  \sqrt{G_{ik}(\pi_{w i k p}+\pi_{w k i p})}
    &\le \sqrt{K_{ik} H_{ik}(w,p)/2}\\
    &\quad +\sqrt{B_i(k,w) B_k(i,p)}
                     +\sqrt{B_i(k,p) B_k(i,w)} .
 \end{aligned}}                                                    \tag{1}
$$
例如取 $w=p=j$，有
$$
   \sqrt{2 L_{ijk}G_{ik}}
       \le \sqrt{K_{ik} B_j(i,k)}
                       +2\sqrt{B_i(j,k)B_k(i,j)} .                 \tag{2}
$$
与[六腿交换](../../large-charge/labelexchange.md#三角不等式)相比，(1) 的 $H_{ik}$ 中 $i,k$ 同号，必须分别连往 $w,p$。因而上界中没有将一条 $w,p$ 桥与一条 $i,k$ 桥独立配对的项。

## 只给每枚变量一次幂

取三种相隔 $120^\circ$ 的平面方向，每种零向量再除以 $\sqrt{3/2}$，使异向之间的收缩恰为一。$i,k$ 各用一种方向，$w,p$ 共用第三方向。用 $U_i,U_k,U_w,U_p$ 表示按各窗求和后的这些复读数。对六个实变量 $x,x',y,y',z,z'$ 取多项式
$$
   P=\left\langle
      (1+\mathrm ixU_i)(1+\mathrm ix'U_i)
      (1+\mathrm iyU_w)(1+\mathrm iy'U_p)
      (1+\mathrm izU_k)(1+\mathrm iz'U_k)
                                      \right\rangle .
$$
它是实稳定的。确实[球面锥管](../../continuity/cone-source.md#实铁磁图)给出源 $\mathrm i\sum_l t_l U_l$ 的配分有稳定多项式逼近，在全部 $\Im t_l>0$ 时先把全部空轴反号，并以正小量补在锥轴上再撤去即可。对上半平面变量 $r$，操作 $1+r\partial_{t_l}$ 保持稳定，因为 $\partial_{t_l}\log$ 的虚部非正，而 $-1/r$ 的虚部为正。六次操作后把原来的 $t_l$ 都置零并取极限，即得 $P$。偶性给实系数。

设 $X=x+x',\ Z=z+z',\ q=yy',\ r=zz',\ h=yw+y'p$。写 $P=P_0+XP_1+xx'P_2$。按配对逐项展开，
$$
 \begin{aligned}
  P_0 &=1-ZG(k,h)+2qr B_k(w,p),\\
  P_1 &=-G(i,h)-Z[G_{ik}-q H_{ik}(w,p)]+2rB_k(i,h),\\
  P_2 &=2qB_i(w,p)+2rK_{ik}+2Z B_i(k,h)
                        -4qr(\pi_{w i k p}+\pi_{w k i p}).
 \end{aligned}
$$
最后一项里，$w,p$ 不能互连，$i,k$ 也各不能自配，余下两种次序分别有四种标签分配。对固定的实 $y,y',z,z'$，稳定性给 $P_1^2\ge P_0P_2$，例如令 $x=x'$ 后判别实根。

## 消去一次项

先取所有窗严格正，其他情形由连续性。取任意 $y,y'>0$，使 $0<q<G_{ik}/H_{ik}(w,p)$。取任意 $R>0$，令
$$
       r=-R,\qquad
       Z=-\frac{G(i,h)+2R B_k(i,h)}{G_{ik}-q H_{ik}(w,p)} .
$$
总有实 $z,z'$ 实现，因其积为负。此时 $P_1=0$ 且 $P_0>0$。后者用[一访的核上符号](../traceaxis/active.md#一访的矩阵)，
$$
      2 G(k,h) B_k(i,h)
             \ge G_{ik} B_k(h,h)\ge 2q G_{ik} B_k(w,p).
$$
故 $P_2\le0$。除以 $4qR$ 后送 $R\to\infty$ 得
$$
     \pi_{w i k p}+\pi_{w k i p}\le
       \frac{K_{ik}}{2q}+
       \frac{B_i(k,h) B_k(i,h)}{q[G_{ik}-q H_{ik}(w,p)]}.
$$
乘上 $G_{ik}$，先对 $y/y'$ 优化，第二项分子除以 $q$ 后的下确界就是 (1) 末两根号之和的平方。再取 $q$ 的下确界，只须用
$\inf_{0<s<1} (a^2/s+b^2/(1-s))=(a+b)^2$ 即得 (1)。

## 一个矩阵形式

以下 $i,k$ 是格点，取非负速率表 $v$。若 $G_{ik}=0$，同一对标签的路径质量也是零，下式中对应商以零计。对 $D=\operatorname{diag}v$、$R_{ik}=K_{ik}/G_{ik}$，有
$$
 \int T(v)^2\,d\mu_{w,p}
   \le C\left[
      w^{\mathsf T} G D R D G p+
         \sum_{ik}v_i v_k\,\frac{B_i(k,w)B_k(i,p)}{G_{ik}}
        \right].                                                   \tag{3}
$$
确实同号源的 Rayleigh 给 $q H_{ik}(w,p)\le G(i,h)G(k,h)$，其中 $h=yw+y'p$ 及 $q=yy'$。把负源固定为 $\bar z_h$，在正源取零处用异位对数二阶导非正，即得此式。对 $y/y'$ 优化可见 $H_{ik}(w,p)\le2(G_{iw}G_{kp}+G_{ip}G_{kw})$。将 (1) 平方，乘 $v_i v_k$ 求和并按真实时间在桥上切两次，即为 (3)。首项中 $\operatorname{tr}(D R D G)$ 正好是二荷二阶矩的一半。此处没有证明 $R$ 半正定，也没有将 (3) 的右端统一上界为二荷二阶矩乘 $G(w,p)$。
