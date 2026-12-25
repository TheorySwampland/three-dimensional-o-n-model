# 真四荷接三根外腿时的相对下界与远镜范数

**研究推导，待复核。** [真四荷的六次方传递](../replica/sixth.md)已经确定同点四枚反端全在远处的系数。这里把一枚留在近处。由和低一阶的交错性，三根远腿的混合量至少保留真三荷比的固定比例，即使该比趋零。还可在远镜的反射范数中读出真三荷方向。没有证明混合量恰按三次方传递。

## 结论

取三维最近邻零场球面，$N=3,4$，[偶周期磁化率端点](../../continuity/endpoint.md)、W 与磁盒和上指数二。先送热力学极限，取[充分频繁的内端](../replica/frequent.md#结论) $r$，使[三荷](../replica/cube.md)和[四荷](../replica/sixth.md)的区间结论同时可用。外端 $s\gg r$ 为二进可积二荷牛顿纪录，$s g_s/(r g_r)\to1$。记
$$
 \begin{aligned}
   &z=s^1+\mathrm i s^2,\qquad
   K_m(l)=\langle z_0^m\bar z_{l e_1}^m\rangle,\qquad
   g_l=K_1(l),\quad u_m(l)=\sqrt{K_m(l)},\\
   &c_l=\frac{u_2(l)}{\sqrt2\,g_l},\qquad
   \tau_l=\frac{u_3(l)}{\sqrt6\,g_l^{3/2}},\qquad
   \sigma_l=\frac{u_4(l)}{\sqrt{24}\,g_l^2},\\
   &B_m(f_1,\ldots,f_m)=\frac1{m!}
              \left\langle z_0^m\prod_j\bar z_{f_j}\right\rangle ,
       \qquad h_l(i)=\frac{\phi(i/l)}{l^3 g_l} .
 \end{aligned}
$$
$\phi$ 非负光滑，紧支在 $(8,9)^3$，$(G*\phi)(0)=1$，$G(x)=1/|x|$。幂表示重复。取子列使 $c_s/c_r\to\lambda\in[0,1]$，写
$$
                a_{r,s}=\frac{B_4(h_r,h_s^3)}{\sigma_r} .
$$
则
$$
 \boxed{\begin{aligned}
    \liminf\frac{a_{r,s}}{\tau_s/\tau_r}
       &\ge \frac{1+3\lambda+(1-\lambda)(1+\lambda+\lambda^2)^2/3}{4}
                       \ \ge\ \frac13 ,\\
       \limsup a_{r,s}&\le\frac{\lambda^2(2+\lambda+\lambda^3)}4 .
 \end{aligned}}                                                       \tag{1}
$$
特别在 $\lambda=0$ 时首式仍读实际的比。三枚 $h_s$ 还可换成各自的非负光滑窗，母窗都紧支在 $\{x_1>0\}$ 且中心牛顿势为一，混合量之比趋一。这一替换也不需 $\lambda>0$。

取 $p=\sqrt{g_r} h_r$，$\eta=g_s/g_r$，以 $\Sigma$ 表整面 $x_1=s/2$，令 $\Theta$ 为反射加复共轭。用 $\langle L,M\rangle_\Sigma=\langle L\,\Theta M\rangle$，定义
$$
       A_j=\frac{z_0^{j+1}\bar z_p}
                       {u_{j+1}(r)\eta^{j/2}},\qquad
       V_j=\frac{z_0^j}{u_j(s)},\qquad 1\le j\le3 .
$$
于是 $\|V_j\|_\Sigma=1$。在 $a_{r,s}\to a$ 的任意子列上，
$$
 \boxed{\begin{aligned}
       \langle A_3,V_3\rangle_\Sigma&\longrightarrow 2a ,\\
     0\le\limsup\big(\|A_3\|_\Sigma-\langle A_3,V_3\rangle_\Sigma\big)
                                    &\le C\lambda^4 .
 \end{aligned}}                                                       \tag{2}
$$
故当 $0<\lambda<1$ 时，$\limsup\|A_3-2aV_3\|_\Sigma/(2a)\le C'\sqrt\lambda$。此处先取固定极限比 $\lambda$，再考察其变小时的常数。未在 $\lambda=0$ 时以 $a_{r,s}$ 为单位给出相对反射误差。

## 交错的两个首一多项式

置
$$
      P_m(x)=\frac{B_m((x h_r+h_s)^m)}{B_m(h_r^m)},\qquad L_m=P_m(0).
$$
单点投影给出 $B_3(h_l^3)\sim\tau_l$，$B_4(h_l^4)\sim\sigma_l$，$l=r,s$。按[三荷的混合量](../replica/cube.md#结论)、[四荷的两枚外腿](../replica/outward.md#结论)及[四根参数](../replica/sixth.md#四个实根)，在 $a_{r,s}\to a$ 的子列上有
$$
 \begin{aligned}
       P_3(x)&\longrightarrow x^3+3x^2+3\lambda x+\lambda^3,\\
       P_4(x)&\longrightarrow x^4+4x^3+6\lambda x^2+4a x+\lambda^6 .
 \end{aligned}                                                       \tag{3}
$$
这里三荷页取的母窗支在 $(2,3)^3$，可在该页改用半径 $4r,4s$ 和母窗 $16\phi(4x)$，因 $g_{4l}/g_l\sim1/4$，各窗只差趋一的因子。外端向外补固定倍率时牛顿核给出相同振幅，纪录常数至多作固定倍放宽，内端的固定倍率性质由所用列的选法保证。$a_{r,s}$ 本身有界，因为 $P_4$ 的根均为非正实数，根的相反数之和趋四。

由[两个次数的交错](../replica/majorization.md#交错后的乘积比较)，记 $-b_j$ 为 $P_3$ 的根，则
$$
           R(x)=\frac{P_4(x)}{P_3(x)}
                    =x+d-\sum_{j=1}^3\frac{w_j}{x+b_j},
                       \qquad w_j\ge0,\quad b_j>0 .
$$
有重根时先消去公因子，交错给剩余简单极点的留数非正，其余位置取 $w_j=0$。有限半径的端值严格正。上述关系可以先在有限图使用，再按系数收敛传递。比较无穷远的前三个系数，
$$
      d\longrightarrow1,\qquad
      \sum_j w_j\longrightarrow 3(1-\lambda),\qquad
                     0\le L_4/L_3=R(0)\le d .
$$
还有 $L_4/L_3\to\lambda^3$。这在 $\lambda>0$ 时直接由 (3) 得到。若 $\lambda=0$，固定 $\epsilon\in(0,1)$，在区间内选 $c_l/c_r$ 首次降到 $\epsilon$ 以下的二进半径 $l$。相邻比一致趋一，故 $c_l/c_r\to\epsilon$，两段倍率均趋无穷。前段 $[r,l]$ 的对应比趋 $\epsilon^3$，后段的比至多 $1+o(1)$。此处用[四荷条件向外延续](../replica/sixth.md#在区间上延续回归列的条件)及[三荷条件向外延续](../replica/majorization.md#向外延续三荷纪录)。因 $L_4/L_3$ 在两段上精确相乘，令 $\epsilon\downarrow0$ 即得。

现在
$$
     \frac{P_4'(0)}{L_3}
       =1+\sum_j\frac{w_j}{b_j^2}
                          +\frac{L_4}{L_3^2}P_3'(0),\qquad
     \sum_j\frac{w_j}{b_j}=d-L_4/L_3 .
$$
左端为 $(4+o(1))a_{r,s}/(\tau_s/\tau_r)$。对右端第二项用 Cauchy，当 $\lambda<1$ 时下极限至少是 $(1-\lambda^3)^2/[3(1-\lambda)]$，$\lambda=1$ 时直接用零。第三项在 $\lambda>0$ 时趋 $3\lambda$，$\lambda=0$ 时用非负性。这证明 (1) 首行，其右端至少为 $1/3$，因 $(1+\lambda+\lambda^2)^2\ge1$。

若 $0<\lambda<1$，(3) 的三次式为
$$
              (x+\lambda)(x^2+(3-\lambda)x+\lambda^2) .
$$
中间根为 $-\lambda$，由交错，四次式在此处非负。代入即得 (1) 末行。两个端值可直接按四个根参数的和与平方和确定。$\lambda=0$ 时至多一个参数非零，$\lambda=1$ 时全是一。

## 只留一根近腿时换外窗

以下论证对 $2\le m\le4$ 一样。取两枚上述允许的外窗 $u,v$，令 $w=(1-t)u+tv,\ D=v-u$，$0\le t\le1$。按定标都满足 $V(0,w)\to1$，其中 $V$ 是平面普通二点。对 $B_m(w^{m-2},f,g)$ 记为 $L(f,g)$。它至多有一个正方向，由[固定同号标签的实稳定性](../traceaxis/direction.md#任意固定正号表)，给其余方向取 $m-2$ 次非负方向导数即得。具体地，在正系数的 $u,v,h_r$ 三个方向上写谱，二次式沿任一内点方向实根，故在其正交补上非正。因而
$$
      L(w,f)L(w,g)/L(w,w)-L(f,g)
$$
为半正定核。对 $D,h_r$ 用 Cauchy，并用 $L(h_r,h_r)\ge0$，得到
$$
 \left|\frac{L(D,h_r)}{L(w,h_r)}-\frac{L(D,w)}{L(w,w)}\right|^2
          \le\frac{L(D,w)^2}{L(w,w)^2}-\frac{L(D,D)}{L(w,w)} .
$$
由外端的单点投影，$L(D,w)/L(w,w)$ 及 $L(D,D)/L(w,w)$ 都一致趋零，因为各项在相应真荷单位下只读中心势的乘积，有限次多项式给出关于 $t$ 的一致性。故 $\partial_t\log B_m(h_r,w^{m-1})=o(1)$。积分及极化即得相对比较。这个证明甚至可把 $h_r$ 换成任一非零非负窗；只需外端单点投影成立。不同外窗时先用固定数目的等权平均，再按多线性反解。

依次把一枚 $w$ 固定为任意非负窗，剩余变量仍是齐次稳定式。上一步的相对比较给这份式子关于剩余外窗的同一输入，故可以递推。于是，哪怕 $m-1$ 根已任意指定为非零非负窗，归一外窗的最后一根仍可作相对替换。只要剩余次数至少二，就能再使用一次上述半正定核。在内端开始相同递推，也可以相对误差更换内窗。这里没有给固定腿留一致正底的要求，因而允许厚壳中心势归一后的两端真实振幅差很多。

## 把远镜中的主方向单列

设 $y=s e_1$，以 $u$ 表在 $y$ 附近半径 $s/10$ 内的光滑径向格点概率窗，母窗固定。对 $1\le j\le3$，有
$$
      \left\|V_j-
              \frac{(\Theta\bar z_u)^j}{\sqrt{j!}\,g_s^{j/2}}
             \right\|_\Sigma=o(1).
$$
这是[固定比例径向替换](../radiallaw/point.md#在外尺度换成径向球平均)在三个次数上的形式。直接展开平方，由普通 Wick、[真三荷取等](../replica/descent.md#结论)及真二荷的对应式，三项去掉系数后都趋一。因为所有普通腿的缩并只会跨面，径向平均不改变牛顿势。故用 $u/g_s$ 替代 $h_s$ 的相对比较，得到
$$
     H_j:=\langle A_j,V_j\rangle_\Sigma
         =\sqrt{j+1}\,
           \frac{B_{j+1}(h_r,h_s^j)}
                   {u_{j+1}(r)/\big(\sqrt{(j+1)!}\,g_r^{(j+1)/2}\big)}
                      (1+o(1))+o(\|A_j\|_\Sigma).                   \tag{4}
$$
乘数是因为 $p=\sqrt{g_r} h_r$，而 $u/g_s$ 的极限中心势为一。此式中的比在 $j=1,2,3$ 依次趋于 $1,\lambda,a$，第一项用[一根远磁腿](../replica/majorization.md#一根远磁腿)。

再记 $A_0=z_0\bar z_p/\sqrt{g_r}$。因普通四腿的配对上界，$\|A_0\|_\Sigma\le C$。的确，同侧两点贡献 $V(0,p)^2/g_r=O(1)$，跨面项至多 $C g_s/g_r$，用普通磁窗阶矩即可。对 $1\le j\le3$ 在 $j$ 枚 $+0$ 和 $j$ 枚 $-y$ 的背景上另取四标签 $+0,-y,-p,+\Theta p$，由[四标签三角](../../large-charge/labelexchange.md#三角不等式)得
$$
     0\le\|A_j\|_\Sigma-H_j
        \le
        \eta^{-1/2}\frac{u_{j+1}(s)}{u_{j+1}(r)}
                    \frac{u_j(r)}{u_j(s)}
                          \|A_{j-1}\|_\Sigma .                       \tag{5}
$$
左端是反射 Cauchy。四标签取窗时可直接用正源线性代换，或在逐点式中取加权二阶范数的反三角不等式。右端系数分别趋于 $\lambda,\lambda^2,\lambda^3$。后两项是相邻次数的 $L_{j+1}/L_j$ 乘趋一因子，在 $\lambda=0$ 时同样用前面的首次降到固定比例的两段论证。

逐次将 (4) 代回 (5)，把 $o(\|A_j\|_\Sigma)$ 吸收到左边，得到所有范数一致有界，
$$
           \limsup\|A_1\|_\Sigma\le \sqrt2+C\lambda,\qquad
           \limsup\|A_2\|_\Sigma\le \sqrt3\lambda+C'\lambda^2 .
$$
再用一次即得 (2)。在 $\lambda>0$ 时，(1) 给 $a\ge\lambda^3/3$，而垂直于 $V_3$ 的分量的范数平方为 $(\|A_3\|_\Sigma-H_3)(\|A_3\|_\Sigma+H_3)$，故得到相对范数的结论。
