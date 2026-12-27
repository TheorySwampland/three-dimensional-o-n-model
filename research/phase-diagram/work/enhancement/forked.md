# 条件二点的径向 Poisson 方程不保持超模性

研究推导，待复核。沿用[半径二阶式](../resample/rotation.md)的 $N=4$ 两张平面，用[左扭转记号](oar.md#条件角核)在扭角为零时的 $\mathcal L=\mathcal L_0$。在固定图中，$J_e$ 的单边增量给
$$
         \operatorname{Cov}_\mu(P_e+U_e,-\mathcal L h)
                =\mu\sum_{i\ne j}
                        (\partial_{J_e} B_{ij})h_{ij},
                     \qquad \partial_{J_e}B_{ij}\ge0.               \tag{1}
$$
这里 $B_{ij}=P_{ij}U_{ij}$，$P,U$ 为两份带半径的条件角二点，$\mu$ 为真表。若每个 $f$ 都能把 $P_f+U_f$ 居中后写为异点混合二阶偏导非负的 $h$ 所给的 $-\mathcal Lh$，便可由 (1) 和条件圆周 Ginibre 得全两键正性。下述例子排除这个充分条件，仅涉及条件均值的径向部分。

## 菱形的反号

四点 $a,b,c,d$，只有 $ac,cb,ad,db$ 四条边，强度全为 $2t>0$。记 $x,y,z,w$ 分别为四点第一平面的平方半径，$q(u)=u(1-u)$。取 $f=ab$，令 $h$ 是
$$
         -\mathcal L h=P_{ab}+U_{ab}-\mu(P_{ab}+U_{ab}) .           \tag{2}
$$
则对任一光滑解，
$$
 \boxed{\qquad
      \int_{[0,1]^4} q(z)q(w)h_{zw}\,dx\,dy\,dz\,dw
                    =-\frac5{864}t^6+O(t^8).
                        \qquad}                                      \tag{3}
$$
故小 $t$ 时，即使只要 $c,d$ 这一对二阶偏导非负也不行。

## 逐次展开

以下以 $\bar u=u-1/2$ 记居中坐标。下标 $[j]$ 表 $t^j$ 系数，$\mathcal L_{\rm ind}$ 表独立均匀律时的算子
$$
        \sum_u\big((1-2u)\partial_u+q(u)\partial_u^2\big).
$$
对各角图用修正 Bessel 展开，$I_j(2t p)/I_0(2t p)$ 在 $j\ge1$ 的首项是 $(tp)^j/j!$，这里 $p$ 是一条边两半径之积。所有所需项在闭方盒一致，端点的坐标平方根在积分后成对出现。因图二部，$P_{ab},U_{ab}$ 只有偶次幂，每个 $B_{ij}$ 也只有偶次幂。

写 $G=P_{ab}+U_{ab}$，把 $(x,y,z,w)$ 同时换成 $(1-x,1-y,1-z,1-w)$ 记为互补。则
$$
 G_{[2]}=xy(z+w)+\text{互补}
    =\tfrac12+2\bar x\bar y+\bar x(\bar z+\bar w)+\bar y(\bar z+\bar w).
$$
到四次时，各项都只用 $z,w$ 中一个。六次中同时依赖 $z,w$ 的部分为
$$
                     -\tfrac74 x^2 y^2 zw(z+w)+\text{互补}.         \tag{4}
$$
确实在第一张圆周图上从 $a$ 到 $b$ 的单位外流，按经 $c$ 及经 $d$ 的两份净流分配。单路在二次给出 $xyz$ 或 $xyw$。额外分配 $(2,-1),(-1,2)$ 在六次分别给 $x^2 y^2 z^2 w/4$ 或交换 $z,w$。各边的零频权消去后，分母是 $1+2t^4 xyzw+O(t^6)$。因此系数为 $1/4-2$。

略去常数项，设近似解是 $t^2 h_2+t^4 h_4+t^6 h_6$。在每次将 (2) 的右边及已经算出的 $\mathcal L-\mathcal L_{\rm ind}$ 项相加，去掉均匀平均，用 $(-\mathcal L_{\rm ind})^{-1}$ 求解。这里只对多项式操作，独立 Legendre 基即可。第二次给
$$
 (h_2)_{xy}=\tfrac12,\quad
 (h_2)_{xz}=(h_2)_{xw}=(h_2)_{yz}=(h_2)_{yw}=\tfrac14,\quad
 (h_2)_{zw}=0,
$$
因为每份居中二点乘积的本征值是四。$B_{ij,[2]}$ 对异点仅在原边上非零，等于 $q(r_i)q(r_j)$。所以 $h_4$ 仍分成只用 $z$ 或只用 $w$ 的项。到六次时，$B_{ij,[2]}(h_4)_{ij}$ 也不能同时用到 $z,w$。

取 $\bar z\bar w$ 分量，设 $E_0$ 为方盒均匀积分。由上面得到
$$
        4 E_0[\bar z\bar w h_6]
       = E_0\bigg[\bar z\bar w
              \bigg(G_{[6]}+
                  2\sum_{i<j} B_{ij,[4]} (h_2)_{ij}\bigg)\bigg].
$$
在右侧，(4) 给 $-7/1296$，用 $E_0(\bar z z^2)=E_0(\bar z z)=1/12$。$ab$ 一项有
$$
                B_{ab,[4]}=q(x)q(y)(z+w)(2-z-w),
$$
故再给 $-1/2592$。$ac$ 一项在四次涉及外路的部分为
$$
             q(x)q(z)\,[yw+(1-y)(1-w)],
$$
因为 $P_{ac}$ 的外路三次项是 $xyzw$。该项在 $\bar z\bar w$ 上为零，由 $E_0[\bar z q(z)]=0$。另外三条原边同理。$cd$ 的乘子 $(h_2)_{zw}$ 已为零。因此
$4 E_0[\bar z\bar w h_6]=-5/864$。
两次分部给 $E_0[q(z)q(w)h_{zw}]=4 E_0[\bar z\bar w h]$，即是所需首项。

## 误差

上述多项式近似的残差除常数外为 $O(t^8)$，因 $\mu\mathcal L h=0$，用真实常数居中后仍为 $O(t^8)$。小 $t$ 时 $\mu$ 密度在方盒上与一一致可比。$B_{ii}=q(r_i)$，异点项有界为 $C t^2 q(r_i)q(r_j)$，故 $B$ 按半正定序支配对角部分的一半。由[双线性分部](oar.md#半径的检验)及独立 Jacobi 算子的 Legendre 谱，$-\mathcal L$ 在 $\mu$ 的均值零函数上有一致正谱隙。将方程与误差本身配对，得到任一光滑解与近似之差去掉常数后在均匀 $L^2$ 中为 $O(t^8)$。这已足够验证 (3)，不需要二阶导数的一致估计。
