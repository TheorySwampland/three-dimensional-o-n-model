# 有号磁窗只有两处负系数时的统一四阶界

**研究推导，待复核。** 取有限零场铁磁 $O(d)$ 单位球面图，$d\ge4$。直接依赖[相对角根](../contraction/pencil.md)、[相对角根的场腿分配](../contraction/share.md)、原单元的[两荷源逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)与[中心化压强](../../../ising-to-o-n/work/walsh/finite/pencil.md#对称行列式与收缩)。最后接[单列公式](column.md)。与[任意有号窗的支集代价](shadow.md)是不同证明。

## 结论

设 $v$ 逐项非负，$o_1,o_2$ 为两处点，$r,s$ 为任意实数。令
$$
              D=\sum_i v_i s_i-r s_{o_1}-s s_{o_2}.
$$
则
$$
            \boxed{\qquad
                    E|D|^4\le C_d(E|D|^2)^2.
                   \qquad}                                          \tag{1}
$$
常数不读 $v$ 的支集大小、图、耦合或 $r,s$。允许所有系数同时反号。若两处点相同，补入一根独立自旋并取第二个系数零。先把 $v$ 在两处的系数并到 $r,s$，以下 $v$ 只读剩余图。固定非单位半径也可直接乘入耦合和系数。

## 条件于两根方向

写两根方向为 $e,f$，$c=e\cdot f,\ t=1-c$。两点间的直接边强记为 $J$，它们在剩余图产生非负表 $a,h$，方向分别是 $e,f$。记 $A=\sum v_i s_i$，$Z$ 为垂直于这两根方向的一根单位轴，$Y=Z\cdot A$。给剩余图再加场 $uY$，配分记作 $F_u(c)$，$u$ 实，$F=F_0$，不含直接边。用 $E_c$ 表无附加场的条件均值，$B_c=E_c Y^2$，$B=B_1$。

任意另一单位轴 $b$ 垂直于 $Z$ 时，有
$$
          E_c e^{w b\cdot(A-E_c A)}\le e^{w^2 B_c/2},\qquad
                   E_c e^{wY}\le e^{w^2 B_c/2}.                    \tag{2}
$$
确实用 $b,Z$ 两轴，沿 $b$ 的实背景允许正负，正交补的实背景保留不动。将[原单元的二元行列式](../../../ising-to-o-n/work/walsh/finite/pencil.md#荷变量与二元实稳定性)中 XY 的逼近替换为[球面两荷源逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)即可。具体用 $z_i=b\cdot s_i+\mathrm i Z\cdot s_i$，正负荷源分别取 $(q_i+xv_i)/2,(q_i-yv_i)/2$，$q_i$ 是沿 $b$ 的实场。$x,y$ 在上半平面时，分别乘 $-\mathrm i,\mathrm i$ 后两荷实部为正，且总次数平衡使乘积不变。允许 $v_i=0$ 由极限。所得二元实稳定多项式在 $x=y=w$ 时逼近 $E_c e^{\mathrm i wY}$，在 $x=-y=w$ 时逼近 $E_c e^{w b\cdot A}$，均已在原点归一。由所引文 (4)–(5) 的同一矩阵收缩得到 (2)。因此
$$
             E_c|A-E_c A|^4\le C_d B_c^2 .                            \tag{3}
$$

## 平均角度后横向方差仍与同向点可比

角度本身按 $e^{Jc}F(c)$ 乘两根独立角的先验后归一，以下 $E$ 包含此平均。将[相对角根](../contraction/pencil.md#结论)用在保留实背景 $uY$ 的图，写
$$
     F_u(c)/F_u(1)=\prod_j[1-\lambda_j(u)t],\qquad
       0<\lambda_j(u)<1/2,\qquad K_u=\sum_j\lambda_j(u).
$$
$u=0$ 时简记 $\lambda_j,K$。角根公式还可代入 $c=2$，因为两边关于 $c$ 都是整函数。左边把场和相互作用展开作实配对后，只用外腿方向的内积，系数绝对值在紧集上可用把所有外腿同向、同时增大各场强的配分支付。特别对于 $c\ge0$ 有
$$
                         F_u(c)\ge F(c).
$$
每条从 $Z$ 到平面内的开路线权是零，新增的 $Z$ 腿只可能成双出现。由 $c=2,0$ 的这两次比较及 (2)，
$$
       \frac23 K-u^2B/2\le K_u\le2K+u^2B/2 .                         \tag{4}
$$
左边用 $\tfrac23 x\le\log(1+x)\le x$，右边用 $x\le-\log(1-x)\le2x$，均在 $[0,1/2]$。

令 $\alpha=(d-1)/2,\ L=1+J+K,\ L_u=1+J+K_u$。对所有 $u$，
$$
      I_u=\int_0^2 [t(2-t)]^{\alpha-1}e^{-Jt}
                       \frac{F_u(1-t)}{F_u(1)}\,dt
                                \asymp_d L_u^{-\alpha}.
$$
上界由乘积不超过 $e^{-K_u t}$，下界只取 $0\le t\le1/L_u$。按 (4)，$L/L_u$ 和 $L_u/L$ 都至多为 $C(1+u^2B)$。从而
$$
 c_d\frac{1+u^2 B/2}{(1+u^2B)^\alpha}
 \le E e^{uY}
     =\frac{F_u(1)}{F(1)}\frac{I_u}{I_0}
 \le C_d(1+u^2B)^\alpha e^{u^2B/2}.
$$
为使下界足够大，将其中分子换成 $\cosh(u\sqrt B)$，由 $Y$ 的反号对称及偶次矩下界可直接这样做。$B>0$ 时取 $u=C_d'/\sqrt B$，使下界大于二。上界在 $2u$ 仍有常数界，由 $|e^x-1|\le |x|e^{|x|}$ 和 Cauchy 得 $EY^2\ge c_d B$。同时由上界有 $EY^4\le C_d B^2$。$B=0$ 时 $v$ 恒零。故
$$
                   E B_c\ge c_d B,\qquad E B_c^2\le C_d B^2,
                  \qquad E B_c\le E|D|^2 .                          \tag{5}
$$
这里 $Z$ 可随两锚方向转动，只需垂直于它们。最后一式因为 $Y=Z\cdot D$。结合 (3) 已控制条件中心化部分。

## 余下的条件均值

以 $T_c$ 记该角下的横向二点双线性型。共同转动给
$$
                 E_c A=P(t)e+Q(t)f,\qquad
                  P(t)=T_c(a,v),\quad Q(t)=T_c(h,v).
$$
例如将平面内任一轴朝 $Z$ 旋转，对相应的场和 $Y$ 作一次分部即得。由[场腿分配 (1)–(3)](../contraction/share.md#子表和任意测试窗)，有非负有限测度 $\rho,\eta$ 支在 $\{0,\lambda_j:j\ge1\}$ 上，使
$$
         P(t)=\int\frac{d\rho(\lambda)}{1-\lambda t},\qquad
         Q(t)=\int\frac{d\eta(\lambda)}{1-\lambda t},
 \qquad |d\rho-d\eta|\le C\sqrt{1-2\lambda}\,(d\rho+d\eta).          \tag{6}
$$
补充末式的理由。先在第二组场加 $\epsilon v$，将这一份当作子表，应用所引文 (1) 并除以 $\epsilon$。所得 $P$ 的留数测度质量为同向点的横向二点，故有界。相同地，$f\cdot(E_1 A-E_c A)$ 有表示 $t\int(1-\lambda t)^{-1}d\zeta$，其中 $|d\zeta|\le\sqrt{1-2\lambda}\,d\rho$。这里 $E_1 A$ 是两根方向同为 $f$ 时的向量。令 $\epsilon\downarrow0$，取弱极限。因配分在复紧集局部一致收敛，非零的极限参数必须来自原来的根，允许质量到零。交换两组给 $Q$ 的测度。再用 $f\cdot E_c A=(1-t)P(t)+Q(t)$，比较所有 $t$ 的系数，由紧区间上多项式稠密得
$$
                         d\zeta=(1-\lambda)d\rho-\lambda d\eta .
$$
在 $\lambda\ge1/4$ 上移项即得 (6) 末式，其余区间直接成立。

置
$$
     A_0=P(0)+Q(0)-r-s,\quad C_0=P(0)-Q(0)-r+s,\qquad
              H=\int\lambda\,(d\rho+d\eta).
$$
则
$$
       E|E_c D|^2\ \ge\ c_d\big(A_0^2+L^{-1}C_0^2+L^{-2}H^2\big).
                                                                    \tag{7}
$$
事实上平面上两根正交方向 $e+f,e-f$ 给
$$
       |E_c D|^2=
        (1-t/2)(P(t)+Q(t)-r-s)^2
          +(t/2)(P(t)-Q(t)-r+s)^2 .
$$
取 $[1/(8L),1/(4L)]$ 和 $[1/(2L),3/(4L)]$，二者在角律下的概率均有固定正下界。前一括号在两段之间至少增加 $H/(4L)$，故平方均值控制 $H^2/L^2$。在两段上每个括号与其零点值之差又都至多 $2H/L$，于是也控制另两项。

反向估计时须注意夹角接近 $\pi$。写 $d_\lambda=1-\lambda t$，它同时不小于 $(2-t)/2$ 和 $1-2\lambda$。用 (6) 及前式两项的平方根，
$$
               |E_c D|\le C\left(
                 |A_0|+\sqrt t\,|C_0|+
                   t\int\frac{\lambda(d\rho+d\eta)}{\sqrt{d_\lambda}}
                                \right).                           \tag{8}
$$
对每个 $\lambda=\lambda_j$，
$$
                 E t^2\le C_d L^{-2},\qquad
             E\frac{t^4}{d_{\lambda_j}^2}\le C_d L^{-4}.
$$
第二式在角律中约去第 $j$ 个根，另一个分母用 $2/(2-t)$，剩下的乘积同直接边至多为 $\exp[-(J+K-\lambda_j)t]$。因此 $t=2$ 端只要求 $\alpha>1$，这正是 $d\ge4$。以 $I_0\asymp_d L^{-\alpha}$ 归一即得。在 (8) 上用四阶范数的积分三角式和 (7) 得
$$
                         E|E_cD|^4\le C_d (E|E_cD|^2)^2 .
$$
结合 (3)、(5) 和 $D-E_cD=A-E_cA$ 得证 (1)。同理将四次改为任意固定 $2\le p<d+1$ 时仍有相应的矩界，常数可依赖 $d,p$。若只扣一根方向，则无需角平均，由 (2) 直接有全阶高斯矩增长。

## 单列中可用的余量

给定任意一列后，若隐藏块维数 $d\ge4$，对每一张剩余表都可取这样的有号窗 $w=v-r e_{o_1}-s e_{o_2}$，这里 $e_{o_j}$ 是位置坐标列。取 $A=ww^{\mathsf T}$ 或其任意实倍数。按[单列记号](column.md)有
$$
       V=3W-(w^{\mathsf T}K w)^2,\qquad
       W=\frac{E|D|^4}{d(d+2)},\qquad w^{\mathsf T}K w=\frac{E|D|^2}d
$$
（式中取倍数一）。因此 $V\le(3-c_d) W$。允许窗及负位置读可见表。实际 Hessian 包括任意这类固定窗的一元函数 $\psi(z)=H(w\cdot z)$。尚未处理两种符号都占很多位置的窗，也没有将多个这样的秩一 Hessian 直接相加。
