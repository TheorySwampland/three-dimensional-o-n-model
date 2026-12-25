# 三、四分量物理图上所有弱端的实际时间损失

**研究推导，待复核。** 任意有限零场铁磁 $O(N)$ 球面图，$N=3,4$，允许各点有不同的确定半径。将[两份真实角矩的行列式](../slow/matter.md)与[一条普通桥的两种染色](../traceaxis/color.md)合用。只从原窗自配的一访出发，允许重新选择一份终窗。不要求高斯性或[平面角图](../arrival/damped.md)中的各份删圈逐点比较。

## 结论

写 $z_i=s_i^1+\mathrm i s_i^2$，实际半径已计在自旋中。令 $F,v\ge0$，
$$
  V(f,h)=\langle z_f\bar z_h\rangle,\quad
    \|f\|^2=V(f,f),\quad Q=\sum_i v_i z_i^2,\quad K(v)=\langle |Q|^2\rangle .
$$
[实际普通桥](../traceaxis/active.md#普通链的绝对时间)记作 $\mu_{f,h}$，质量 $V(f,h)$，在每点的实际时间为 $T_i$，记 $x=\sum_i v_iT_i$。设
$$
       \|F\|=1,\qquad K(v)\le K,\qquad
       B_v(F,F)=\tfrac12\langle Q\bar z_F^2\rangle
                =\int x\,d\mu_{F,F}\ge b>0.
$$
则有只依赖 $N,K,b$ 的常数 $c>0$，可在初图选出 $S$，使 $p=F\mathbf1_S$ 满足
$$
   \boxed{\qquad
      V(p,p)\ge c,\qquad
      \mu_{w,p}\{x\ge c\}\ge c V(w,p)
                  \quad\text{对每一 }w\ge0 .
       \qquad}                                                      \tag{1}
$$
特别地，加入速率 $u v$ 后桥质量至少损失原质量的 $c(1-e^{-cu})$，对一切 $u>0$ 成立。这里 $w$ 位于图上任意位置，允许 $V(w,p)$ 极小。$p$ 是原磁窗的限制，测时仍用整份 $v$。

## 物理势下的损失

把前两轴取作 $A$ 块，余下取作 $B$ 块。写
$$
     r_i=|s_i|^2,\quad a_i=|z_i|^2,\quad
     \lambda=2/N,\quad C=\sum_i v_i(a_i-\lambda r_i).
$$
对 $t\ge0$ 以 $e^{-tC}$ 改律，归一化分母为 $Z_t$，记新的平面磁二点为 $V_t$。由[振幅 FKG](../../os/vector/cluster.md#振幅单调差与正链权)，$V_t$ 逐项非负且随 $t$ 递减，因为给定 $a$ 后平面的实际二点对 $a$ 递增。记 $L_t=V-V_t$，也逐项非负。

由[任意权的二荷指数矩 (1)](../radiallaw/pressure.md#结论)，存在 $0<t_*\le1,\ M<\infty$ 只依赖 $N,K$，使
$$
                       \langle e^{4t_*|C|}\rangle\le M .            \tag{2}
$$
确实该处的 $D_{12}=\sum_i v_i s_i^1 s_i^2$ 等于 $\Im Q/2$，$C=D_{11}+D_{22}$。又由[物理势的一阶式 (2)](../slow/matter.md#在球面对称点的一阶式)有 $\langle C |z_F|^2\rangle=(1-\lambda)B_v(F,F)$。因此 $0<t\le t_*$ 时，
$$
           L_t(F,F)\ge t(1-\lambda)b-C_{N,K}t^2 .
$$
这里 $Z_t\ge1$，分子中 Taylor 余项受 $\tfrac12 t^2\langle C^2 e^{t|C|}|z_F|^2\rangle$ 控制，用 (2)、Cauchy 和[磁窗四阶上界](../amplitude/tilt.md#一根外腿的高阶相对估计)即可。以下固定一个充分小的 $t>0$，再取 $\delta>0$，使 $L_t(F,F)\ge4\delta$。两者只需依赖 $N,K,b$。

## 选出共同的终窗

在 $0\le f\le F$ 上最大化
$$
                         L_t(f,f)-2\delta V(f,F).
$$
代入 $F$ 可见最大值至少为 $2\delta$。任取一个最大点 $f$，令 $S=\{i:f_i>0\}$，$p=F\mathbf1_S$。对 $i\in S$ 可以单独向下变动，故 $L_t(i,f)\ge\delta V(i,F)$。利用 $L_t$ 和 $V$ 的逐项非负性，
$$
     L_t(i,p)\ge\delta V(i,F)\ge\delta V(i,p)\quad(i\in S),
       \qquad V(p,p)\ge L_t(p,p)\ge2\delta .                         \tag{3}
$$

## 任意弱端都要损失

固定 $w\ge0$，设 $W=V(w,p)>0$。略去零半径点。取
$$
       P_i=V(i,p),\qquad h_i=p_i/P_i\quad(i\in S),
                   \qquad h_i=0\quad(i\notin S).
$$
$S$ 上有 $P_i\ge p_i V(i,i)>0$。把[两份角矩的行列式 (1)](../slow/matter.md#两种有序的改动)用在原图和物理势 $-tC$ 的图，得到
$$
 \begin{aligned}
     D&=\sum_i h_i
                   [V_t(w,i)P_i-V(w,i)V_t(i,p)],\\
     D^2&\le L_t(w,p)\sum_{ij}h_i h_j V(i,j)
                             \langle z_i z_j\bar z_w\bar z_p\rangle .
 \end{aligned}                                                       \tag{4}
$$
因 $h_i\ge0$，右边丢掉了一个非负量，并用 $V_t(i,j)\le V(i,j)$。这里只在初图上估计四腿。按两种配对有
$$
     \langle z_i z_j\bar z_w\bar z_p\rangle
            \le V(w,i)P_j+V(w,j)P_i .
$$
事实上在每种配对中，将两条指定链分别染在 $A,B$ 的一根实轴上，每个实端乘 $\sqrt2$。给定两块的平方振幅后两轴分别的二点相互独立为两块上的实读数，均值对 $a$ 单调方向相反，所以 FKG 给出两份均值的乘积上界。于是 (4) 中求和至多为
$$
          2\sum_i h_i V(w,i)\sum_j V(i,j)p_j=2W .
$$
另一方面，由 (3)
$$
             D=\sum_i h_i V(w,i)L_t(i,p)-L_t(w,p)
                         \ge\delta W-L_t(w,p).
$$
写 $d=L_t(w,p)/W\in[0,1]$，有 $\delta\le d+\sqrt{2d}$。特别地
$$
                  d\ge d_*:=\delta^2/(1+\sqrt2)^2 .                \tag{5}
$$

## 从物理势回到实际时间

在 $\mu_{w,p}/W$ 上抽一条桥。按[两种染色 (2)](../traceaxis/color.md#一份公共的底层测度)，在扣完它的 $r-T$ 上抽一份无场 $A$ 块平方振幅 $a'$。置
$$
          C_B=\sum_i v_i(a_i'-\lambda r_i),\qquad C_A=C_B+x .
$$
这对应把同一条普通桥给 $B$ 或给 $A$。相应初图振幅表是 $a'$ 或 $a'+T$，两份边缘是初图的 $a$ 律分别按 $B$ 块和 $A$ 块的条件磁二点倾斜。由 FKG，对任意有界递减 $\phi$，
$$
             \mathbb E\phi(C_A)\le\langle\phi(C)\rangle
                                    \le\mathbb E\phi(C_B).
$$
特别 $\mathbb E e^{-t C_A}=Z_t V_t(w,p)/W$。在每张有限图指数有界，下面的截断只为统一估计。

取 $H\ge1$，令 $\phi(u)=\min(H,e^{-tu})$，则
$\phi(C_B)-\phi(C_A)\le H\min(1,x)$，因为 $t\le1$。只对原图的指数用 (2) 去尾，可得
$$
 \begin{aligned}
     d&\le Z_t d=\langle e^{-tC}\rangle-\mathbb E e^{-t C_A}\\
      &\le M/H+\langle\phi(C)\rangle-\mathbb E\phi(C_A)\\
      &\le M/H+(H/W)\int\min(1,x)\,d\mu_{w,p} .
 \end{aligned}                                                       \tag{6}
$$
固定 $H\ge2M/d_*$，用 (5) 即有 $\int\min(1,x)\,d\mu_{w,p}\ge d_*W/(2H)$。配合 (3)，取 $c=\min(2\delta,d_*/(4H))$ 得 (1)。若 $W=0$，结论平凡。全程没有要求弱桥上的二荷或时间矩有一致上界。

## 原窗上保留的份额

若另给 $\eta>0$，允许 $c$ 依赖 $\eta$，还可要求
$$
                      B_v(p,p)\ge B_v(F,F)-\eta .
$$
事实上 $\|h\|\le1$ 的一切非负窗有 $L_t(h,h)=t(1-\lambda)B_v(h,h)+O_{N,K}(t^2)$，只需在前面的 Taylor 估计中也用 $Z_t=1+O_{N,K}(t^2)$。最大化给 $L_t(p,p)\ge L_t(F,F)-2\delta$。先缩小 $t$，再令 $\delta/t$ 充分小即可。

这不保证 $V(w,p)$ 对给定的原弱端 $w$ 占 $V(w,F)$ 固定比例。另一项限制是测时位置仍可落在 $S$ 外。一般 $N\ge5$ 时也未在此得到所用的两份角矩行列式及两块振幅比较。
