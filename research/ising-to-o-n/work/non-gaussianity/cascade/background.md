# 四次势的二阶响应只须控制三线和四线背景

**研究推导，待复核。** 沿用[单点四次势](quartic.md)的有限图及记号，三、四分量，单位实色，$\mathbb E M_X^2=1$。四分量的两条内线项恰好抵消，三分量的此项对正权上界有利。下面还将三次幂换成三荷二点。仍只在原图上求导。

## 指定配对

取两点 $i,j$，可相同。用 $\Pi[P]$ 表[指定配对表](../arrival/linear.md)的总质量，只除一次原图配分。**这里每个端用 $s^1$**，比所引文的每个端少 $\sqrt2$。记
$$
 \begin{aligned}
    K_r&=\Pi[(i,j)^4,(f,f)^r]  &&(0\le r\le2),\\
    H_r&=\Pi[(i,j)^3,(i,f),(j,f),(f,f)^r] &&(0\le r\le1),\\
    B&=\Pi[(i,j)^2,(i,f)^2,(j,f)^2] .
 \end{aligned}
$$
重复端仍有各自编号。下文 $D_0=D(0)$。有
$$
 \boxed{\begin{aligned}
  D''(0)=\gamma_N\sum_{i,j}a_i a_j\left[
       (1-D_0)K_0-K_2-2(K_0-K_1)
                     +\xi_N(H_0-H_1)-\omega_N B\right] .
 \end{aligned}}                                                    \tag{1}
$$

| $N$ | $\gamma_N$ | $\xi_N$ | $\omega_N$ |
|---|---|---|---|
| $3$ | $192/35$ | $44/7$ | $48/35$ |
| $4$ | $512/3$ | $4$ | $0$ |

例如，设 $V_q=\mathbb E_q M_X^2$、$D_q=V_q^2-\mathbb E_q M_X^4/3$ 用扣掉指定表后剩余平方半径 $q$，磁腿也含实际半径。将对应 $K_0,H_0$ 的未归一桥测度分别记为 $\mu_4,\mu_3$。则 (1) 的方括号也等于
$$
          \int\!\left[D_q-D_0-(V_q-1)^2\right]d\mu_4
                +\xi_N\int(1-V_q)d\mu_3-\omega_N B .             \tag{2}
$$
这是按指定配对先抽没有 $(f,f)$ 的那一部分，再读余图磁矩。因而即使 $V_q$ 一般没有逐条路的单调性，四线部分的上界也只需控制余图四阶亏损的增长量。

## 算系数

写 $J(s)=\sum J_{abcd}s_a s_b s_c s_d$，系数完全对称。令
$$
           R_a=\sum_{b,c,l} J_{abcl}^2,\qquad
           P=\sum_{b,c}(J_{XXbc}J_{YYbc}+2J_{XYbc}^2).
$$
$X,Y$ 各取一块的一根实轴。按两块角旋转，在
$$
      D''(0)=-\operatorname{Cov}((U-1)(V-1),L^2)
$$
中可用 $M_X^2,M_Y^2$ 代替 $U,V$。两枚 $J$ 不许自接，按[去掉完全自接项](quartic.md#去掉完全自接项)的三种接法逐项计数。

* 四线只留两枚 $J$ 全相接，系数 $\gamma_N=4!\sum_a R_a$。$M_X^2 M_Y^2$ 的唯一非零自接是各自同色相接，故减去真空后给 $K_2-2K_1+(1+D_0)K_0$，末后再乘整体负号。
* 三线只许一对同色磁腿分接两端，另两腿如有则自接。系数 $2\cdot4^2\cdot3!$ 乘对应 $R_a$，故 $\gamma_N\xi_N=192(R_X+R_Y)$。
* 两线要求四枚磁腿全接向标记。选给 $i$ 的两枚后，接到两端槽位有 $(4\cdot3)^2$ 种，余下两条内线有两种接法。选同色有两种，异色有四种，故 $\gamma_N\omega_N=576P$。

两块各轴均可独立反号，故只需算 $J_{aabb}$。令 $u_a$ 为第一块的轴指示，$v_a=2u_a-1$。有
$$
 (3-2\mathbf1_{\{a=b\}})J_{aabb}
          =\begin{cases}
               u_a u_b-3(u_a+u_b)/7+3/35,&N=3,\\
               v_a v_b-1/3,&N=4 .
            \end{cases}
$$
依次代入，
$$
        (R_X,R_Y,P)=
        \begin{cases}
          (32/245,12/245,16/1225),&N=3,\\
          (16/9,16/9,0),&N=4.
        \end{cases}
$$
这给出 (1) 的系数表。特别是 $P=0$ 时，旋转不变项与四次谐波项中的两线贡献各自可以不为零。

## 两个方向和三荷

在任意至少三维的实色空间里选平面，令 $z$ 表平面两坐标的复组合，$F$ 为任一实单位方向，$\tau$ 是 $F$ 向该平面投影的长度平方。对 $m=0,1,2$，
$$
 \begin{aligned}
 &\frac{\mathbb E[z_i^4\bar z_j^4 M_F^{2m}]}
         {2^4 4!\,(2m-1)!!}\\
 &\hspace{13mm}=
   \begin{cases}
         K_0,&m=0,\\
         K_1+4\tau H_0,&m=1,\\
         K_2+8\tau H_1+6\tau^2 B,&m=2 .
   \end{cases}
 \end{aligned}
$$
确实每条内线付二，每对外接同色腿付 $\tau$。当 $2\ell$ 枚磁腿接到两枚四荷时，接法数为
$$
    \frac{(2m)!(4!)^2}
      {2^{m-\ell}(m-\ell)!(\ell!)^2(4-\ell)!},
$$
故系数如上。取 $\tau=1,0$ 两个方向，在 $N=3,4$ 用[平面及第三色的相反协方差](quartic.md#去掉完全自接项)即得
$$
 \boxed{\qquad
  0\le K_0-K_1\le4H_0,\qquad
  0\le (1-D_0)K_0-K_2\le8H_1+6B .
          \qquad}                                                  \tag{3}
$$
上述第二个上界仍需两线质量。若直接比较余图亏损，(2) 在正权上界中则不须补回该质量。

记 $C_h(i,j)=\mathbb E z_i^h\bar z_j^h/h!$，$u=W_iW_j$。从[带场的三种接法 (3)](../summable/third.md#有限图的三种接法)在零场读出
$$
         H_0\lesssim C_3(i,j)u,\qquad B\lesssim C_2(i,j)u^2 .
$$
为上控 $H_1$，若 $u\le G_{ij}$，同页在场强一时留下恰一对场腿，因配分比有常数上界，得
$$
     H_1\lesssim
         u\left(C_3(i,j)+u C_2(i,j)+u^2 G_{ij}+u^3\right)
            \lesssim u C_3(i,j)+u^2 G_{ij}^2 .
$$
这里 $C_1=2G$，$C_2\le C_1^2$，范数的固定倍数差均吸入常数。若 $u>G_{ij}$，[三组外腿的计价](quartic.md#三组外腿的计价)取 $r=2,\ \ell=1$ 给 $H_1\lesssim G_{ij}^2u^2$。合并 (1)、(3) 即得
$$
 \boxed{\quad |D''(0)|\lesssim\sum_{i,j}|a_i a_j|\left[
                      C_3(i,j)W_i W_j+G_{ij}^2 W_i^2 W_j^2\right].
             \quad}                                                \tag{4}
$$

在[三维普通磁纪录](quartic.md#三维代价与所需区间)的设定下，令
$H_R^{(3)}=1+\sum_{x\in Q_{2CR}} C_3(0,x)$，右侧至多是
$$
                         C\big(n g H_R^{(3)}+n^2g^4\big).
$$
由[三荷求和](../summable/third.md#用张量三荷之和支付中心时间的方差)知 $H_R^{(3)}=o(\log R)$。这项改善尚未给常数界，且 (2) 中的两份余图仍不同。
