# 两枚真实标记分放在两臂上时的终窗秩一公式

**研究推导，待复核。** 沿用[直连标记后的一访](passive.md#结论)的三维零场最近邻、固定有限 $N\ge3$、原温度偶周期极限、W 和[放大小盒](../frame/zoom.md#结论)的全部假设。特别假设直连桥在内区的二次定标时间除以双弱臂质量后趋零。这里把两枚标记分别放在从外点 $w,w'$ 到内区的两条真实臂上，另一臂的终窗可以独立选取。

## 两个终窗

用 $i,j$ 表两座分离内紧盒里的格点，$f,l$ 为与两座盒子有正距的实光滑紧支内窗。记 $b=b_r,\ g=g_r$，
$$
 A_i=\langle z_w z_{w'}\bar z_i^2\rangle/(m b),\qquad
 p_i(f)=V(i,f)/\sqrt g ,\qquad
 Q_i(f)=\langle\bar z_i^2 z_f^2\rangle/(2b)
                                 =\alpha p_i(f)^2+o(1).
$$
后式由[磁链一访与平移](pole.md#两座盒上的比值)对位置一致，$z=s^1+\mathrm i s^2$。取未归一的同表指定配对
$$
            \Pi(f,l)=\Pi_{(w,f),(w',l)},\qquad \Pi(f,j)=\Pi_{(w,f),(w',j)} .
$$
$T_i^1,T_j^2$ 是相应各臂的实际时间。用编号分开通往 $f$ 的那条臂，定义
$$
 \begin{aligned}
 B_{ij}(f)&=\frac{2}{m b\sqrt g}\left[
          \int T_i^1\,d\Pi(f,j)+\int T_i^2\,d\Pi(j,f)\right],\\
 D_{ij}(f,l)&=\frac{4}{m b^2}\left[
          \int T_i^1T_j^2\,d\Pi(f,l)+\int T_i^2T_j^1\,d\Pi(l,f)\right].
 \end{aligned}
$$
两外点相同时两份贡献分别相等。不同时以下识别的是所写的和，给每一枚标记指定终窗，未指定是哪枚外点走到它。记 $\simeq$ 为误差绝对值按 $r^{-6}\sum_{i,j}$ 后趋零。

存在与所测终窗无关、在给定分离盒上有统一正上下界的 $\beta_{ij},d_{ij}$，满足
$$
 \boxed{\begin{aligned}
    B_{ij}(f)&\simeq\beta_{ij}\,p_i(f),\\
    D_{ij}(f,l)&\simeq d_{ij}\,p_i(f)p_j(l),\\
    d_{ij}&\ \ge\
         \alpha\left(\beta_{ij}+\frac{A_i A_j}{\beta_{ij}}\right)
                                -o_{L^1}(1).
 \end{aligned}}                                                     \tag{1}
$$
最后一行也可换用 $\beta_{ji}$，特别 $d_{ij}\ge2\alpha\sqrt{A_iA_j}-o_{L^1}(1)$。这里允许用同一对内窗，或令它们与两枚标记分属四个区域。证明使用第三实色的任意实场，故所需总颜色数为三。

## 从实第三色取得两个任意窗口

仍用 $\Phi_i=z_w z_{w'}\bar z_i^2/(m b)$，$Z$ 为第三实色乘 $\sqrt2$，$n=z+\bar z+\mathrm i\sqrt2 Z$。取源 $H=z_a+Z_c$，$a$ 为复内窗，$c$ 为实内窗。写
$$
       M_1(H)=\frac{\langle\Phi_i n_j e^H\rangle}{\sqrt g},\qquad
       M_2(H)=\frac{\langle\Phi_i n_j^2 e^H\rangle}{b},\qquad
       L=a+\mathrm i\sqrt2 c .
$$
对 $\Re a\ge0$，[实锥符号](azimuth.md#逐点次数与符号)仍给
$$
                  \Re(M_2(H)\overline{M_1(H)})\ge0 .               \tag{2}
$$
这是允许的闭边界，逐点补小的第一实色再令其趋零。为在 (2) 中先取格距极限，可保留任意固定有限组窗。全部复紧集的绝对展开由共同的第一实色正包络在[整函数界](azimuth.md#逐点次数与符号)中控制。先在固定磁阶有上界且各项一次均值误差趋零的格点列上取聚点，同[直连二访的处理](passive.md#再向同一个格点插入一次)。

$M_1(tH)$ 只有奇次项，$M_2(tH)$ 只有偶次项，后者的常数项由稀疏假设趋零。所需两项在上述极限中为
$$
 \begin{aligned}
     [t]M_1(tH)&=\mathcal L(a,L)
               :=A_i p_j(L)+B_{ij}(a),\\
     [t^2]M_2(tH)&=\mathcal B(a,L)
               :=\alpha A_i p_j(L)^2+\alpha A_j p_i(a)^2
                                               +D_{ij}(a,L).
 \end{aligned}                                                       \tag{3}
$$
右边用相同字母代表相应系数聚点。有限个窗可同时极化。解释两行的归一。

* $n_j$ 接磁源给 $L$，$\bar z_i$ 接磁源给 $a$，外端 $z_w,z_{w'}$ 均无法直接接磁源。第一行若两枚外腿各去 $i$，则按 $\nu_i$ 读取 $V_q(j,L)/\sqrt g$，其均值恢复 $p_j(L)$，正是[第三色公式 (1)](azimuth.md#结论)在一次源上的系数。余下的接法一根外腿到 $j$，另一根经 $i$ 到 $a$，两种分派给 $B_{ij}(a)$。
* 第二行若两外腿都到 $i$，则 $j$ 的两条腿分别接 $L$，按[末图一访 (1)](passive.md#结论)得到 $A_iQ_j(L)$。两外腿都到 $j$ 同理。上述恢复只需先对非负窗取值，再用实极化和复线性组合，因每份 $L$ 只涉及固定有限个真实窗。两外腿若通过 $i,j$ 合成直接桥，则由[稀疏时的例外项](pinned.md#转动第二枚标签)消失。其余是一条经 $i$ 到 $a$、一条经 $j$ 到 $L$，两处各有两种腿的分派，给 $D_{ij}$。在这两次源微分中，末端的编号选择已抵消 $2!$。

先取极限再让正实 $t$ 趋零，以 $t^3$ 除 (2)，得 $\Re(\mathcal B\overline{\mathcal L})\ge0$。取固定正包络窗 $F$，给任意两枚有号实窗 $f,l$，置
$$
       a=\epsilon F+\mathrm i f,\qquad
       c=(l-f)/\sqrt2,\qquad
       L=\epsilon F+\mathrm i l .
$$
取 $F$ 支撑与两盒分离并在给定窗族的支撑上严格正。由于 $A_i>0,\ p_j(F)>0,\ B_{ij}(F)\ge0$，$\mathcal L(F,F)>0$。若 $\mathcal L(f,l)=0$，则 $\mathcal L(a,L)=\epsilon\mathcal L(F,F)$，实部符号给
$\mathcal B(f,l)\le\epsilon^2\mathcal B(F,F)$。送 $\epsilon\downarrow0$ 得
$$
               \boxed{\quad \mathcal B|_{\ker\mathcal L}\le0 .\quad} \tag{4}
$$
要使 $f,l$ 独立，须保留第三色的同格实场。把第三色只放在原窗 $f$ 的同一条射线上不产生 (4) 的全部方向。

## 线性核上的限制

在 (4) 先取 $l=0$。若 $B_{ij}(f)=0$，则 $\alpha A_j p_i(f)^2\le0$，即 $p_i(f)=0$。因 $p_i$ 在正包络上非零，故 $B_{ij}=\beta p_i$，且 $\beta>0$。现在取 $p_i(f)=1,\ p_j(l)=-\beta/A_i$，这正使 $\mathcal L(f,l)=0$。保持两个标量不变，可在两个核里分别加任意实倍数。由 (4)，$D_{ij}(f,l)$ 在这两个仿射空间的乘积上有上界。分别对每个方向都是仿射函数，故它在此处只能是常数。每个仿射空间的线性张成都为对应的全空间，于是双线性式 $D_{ij}=d\,p_i\otimes p_j$。代回 (4) 即得
$$
               d\ge\alpha\left(\beta+\frac{A_i A_j}{\beta}\right).
$$

最后说明怎样在格点上选取系数。先用一枚固定非负非零参考窗 $F_0$，支撑与两盒有正距。取
$$
          d_{ij}=\frac{D_{ij}(F_0,F_0)}
                            {p_i(F_0)p_j(F_0)},\qquad
          \beta_{ij}=\frac{B_{ij}(F_0)}{p_i(F_0)} .
$$
两者由[分离标签界 (3)](pinned.md#两枚互离标签)有统一上界。对 $D_{ij}$ 取两枚负二荷，两个终窗为正磁端。对 $B_{ij}$ 取 $-2i-j$ 和正磁端。指定接法都是相应非负和式的一部分。由 $A_i,A_j$ 的正底及刚证的不等式，可以取一个固定正数，使两比值低于它的位置总体积趋零。否则可在相应位置选出上述聚点而违背不等式。把两个比值从下截到这一正数得到所述选取。另加任何给定的一批终窗后，可在同一有限维论证中保留 $F_0$。所有固定窗的量一致有界，聚点结论即给出 (1)。

因此任意两座分离的非空开盒，任取支撑在它们内部的非负非零光滑时钟，任取远离这两座时钟的非负非零光滑内终窗，按 (1) 求和都得到两枚标记各按指定终窗接入的正下界。再用[高阶占时](limb.md#结论)截断，两臂同时有正时间的结论也成立。两外点不同时这里仍对两种编号求和。两外点相同时可单独取其中一种。这给[同钟双臂下界 (8)](passive.md#两条臂同时有正时间)以外的一条证明，使用该页的末图一访 (1)，不依赖同钟下界。
