# 一枚远标签共同冻结时的辅助反端

**研究推导，待复核。** 取[同点双弱的真实单位](joint.md)及[接入质量](bound.md)的模型，固定有限 $N\ge3$，W，二进可积牛顿内外端 $r\ll s$，$s g_s/(r g_r)\to1$。先送偶周期热力学极限。写
$$
    g=g_r,\qquad b=b_r,\qquad
       W=V(w,0)/\sqrt g,\qquad h=b_s^2/b_r ,
$$
$w$ 为距内区中心 $s$ 量级的格点。$h$ 可换成任意固定质量一光滑内磁窗的真实接入单位，两者由所引页可比。固定 $1<\rho<3/2$，要求 $b_l\lesssim(r/l)^\rho b$ 于 $1\le l\le r$。允许 $c_s/c_r\to0$。

## 图上的输入

给定支在 $Q_{2r}$ 的 $n\ge2$ 枚有编号位置 $y_j$，可重合，$S$ 表全体编号。所有 $y_j$ 取负标签。以 $d_j$ 表到最近其它编号的距离，截在 $1,r$ 之间。用[一根辅助反端](../plateau/relay.md#内窗的选择)逐字的 $u=\sum_{j\in S}U_j$。有
$$
       U_j\le\frac{C(n+1)^{12}}{r d_j^2\sqrt g}
                      \mathbf1_{y_j+Q_{d_j}},\qquad
                            V(U_j,y_j)=\sqrt g .
$$
该页的远标签取 $z_w/W$。在固定倍内盒中，记 $H_w(x,y)=\langle z_w^2\bar z_x\bar z_y\rangle$，用
$$
 \begin{aligned}
    V(w,x)&\asymp W\sqrt g,\qquad
    H_x(w,y)\lesssim W\sqrt g\, b\, (r/d)^\rho,\quad
                           d=1\vee(|x-y|_\infty\wedge r),\\
    H_w(x,y)&\lesssim h g,\qquad H_w(x,x)\lesssim h b .
 \end{aligned}                                                      \tag{1}
$$
第一行用外端磁核及[近端远端三点](../twoplane/regular.md#结论)，第二行用[内点平移式 (2)](joint.md#内盒三点的统一上界)和真点二荷。选 $r$ 为原内尺度的任意固定二进放大倍数时，第二行的常数只需有界于该固定倍数下。以下用 $K\ge1$ 单独表示第二行的共同常数。第一行及内尺度纪录常数对这种放大取一致值，格距门槛可依赖放大倍数，见[稀疏壳的剂量](../summable/outer.md#稀疏壳的剂量)。

## 结论

令 $\bar z_A$ 为表 $A$ 全部负标签的乘积，取
$$
      \chi_j(A)=\frac{\langle z_w^j z_u^{|A|-j}\bar z_A\rangle}
                            {(|A|-j)!},\qquad 0\le j\le |A|.
$$
$u$ 在所有子表及添一枚的表中都不改。$\chi_1(S)>0$，且
$$
 \boxed{\begin{aligned}
     \frac{\chi_2(S)}{\chi_1(S)}&\le K C^n h/W,\\
     \frac{\chi_2(S+f)}{\chi_1(S)}&\le K C^n D h/W,\\
     \frac{\chi_2(S+y_j)}{\chi_1(S)}
                 &\le K C^n\frac{h b}{W\sqrt g}(r/d_j)^{\rho-1}.
 \end{aligned}}                                                     \tag{2}
$$
这里 $f$ 为支在同一内盒的非负普通窗，高度至多 $D/(r^3\sqrt g)$。$C$ 不依赖 $K,n,D$，只用第一行的常数、固定模型、内纪录和 $\rho$。在第一行若去掉阶乘只多 $n-1$，另两行的阶乘已相消。

## 单弱表的删除和添枚

对 $A\subset S$ 且 $m=|A|\ge2$，
$$
                  \max_{k\in A}\chi_1(A-k)
                       \le C\,m \chi_1(A)/\sqrt g .                 \tag{3}
$$
沿用[一枚删除 (6)](../plateau/relay.md#无需全表分母下界)的证明，第二表改为 $z_w z_u^{m-2}\bar z_{A-j}$，$j$ 仍取左边的最大点。若所引页 $l_j\ge1$，同一根式交换给
$$
       \sqrt{\sqrt g\,\chi_1(A-j)}
          \le\sqrt{\partial_{U_j}\chi_1(A)}
                 +\sum_{k\in A-j}\sqrt{V(U_j,y_k)\chi_1(A-k)} .
$$
$z_w$ 是正标签，不是可能交换的负标签。和式由辅助窗选择至多为左边一半。若 $l_j=0$，同一页的同点 $|z_{y_j}|^2$ 下界仍适用于含正标签 $z_w$ 的配平表。两者都给 $\partial_{U_j}\chi_1(A)\gtrsim\sqrt g\,\chi_1(A-j)$，又导数至多 $(m-1)\chi_1(A)$。从 $\chi_1(\{j\})=V(w,y_j)>0$ 归纳得到 (3) 和正性。

固定正源 $u$ 并在正源上作一次 $w$ 导数。依[同号比较](../plateau/relay.md#一根额外腿)，对非空 $A\subset S$ 和 $j\in A$，
$$
  \begin{aligned}
     \frac{\chi_1(A+f)}{\chi_1(A)}
         &\le \frac{\chi_1(y_j+f)}{\chi_1(y_j)}
                       \le C (n+1)^C D ,\\
     \frac{\chi_1(A+y_j)}{\chi_1(A)}
         &\le\frac{H_{y_j}(w,u)}{V(w,y_j)}
                       \le C(n+1)^C\frac b{\sqrt g}(r/d_j)^{\rho-1}.
  \end{aligned}                                                     \tag{4}
$$
第一行的分子可用空表作一次根式交换，上界为常数倍的
$V(w,y_j)V(u,f)+V(w,f)V(u,y_j)$。$V(u,f)\lesssim n D$，$V(w,f)\lesssim WD$，$V(u,y_j)\lesssim n\sqrt g$ 由同一辅助窗构造。最后一式也包含 $l_k=0$ 的各个 $U_k$，此时用 $V(0,x)\le V(0,0)$ 即可。第二行用所引页的近端估计。

## 先把若干负标签取为共同源

令 $F$ 是任意非负内窗，$|F|=\sum_x F_x$，$m\ge2$。对共同负源 $F$ 和任意多枚正向 $u$ 导数，用正标签在已有正标签下的 Rayleigh 比较，得
$$
 \frac{\langle z_w^2 z_u^{m-2}\bar z_F^m\rangle/m!}
      {\langle z_w z_u^{m-2}\bar z_F^{m-1}\rangle/(m-1)!}
          \le \frac{H_w(F,F)}{2 V(w,F)}
          \le C K \frac{h\sqrt g}{W}|F| .                         \tag{5}
$$
也可以先在负源上固定一枚格点标签 $\bar z_y$，则有
$$
 \frac{\langle z_w^2 z_u^{m-2}\bar z_y\bar z_F^{m-1}\rangle/(m-1)!}
      {\langle z_w z_u^{m-2}\bar z_y\bar z_F^{m-2}\rangle/(m-2)!}
       \le \frac{H_w(y,F)}{V(w,y)}
       \le C K\frac{h\sqrt g}{W}
              \bigg(\sum_{x\ne y}F_x+\frac b g F_y\bigg).          \tag{6}
$$
两式都在 $\langle e^{z_p+\bar z_F}\rangle$ 上先作规定的负源导数，随后对 $p$ 作正源导数并置零。对 $p$ 有实稳定逼近，因为原两类变量同次数，可以将正变量乘 $-\mathrm i$，负变量乘 $\mathrm i$，所冻结的负标签再付一个不影响稳定性的常数。用[平面稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)的边界特化和偏导闭包即可。总荷配平给所写的阶乘。两式右边的第一个比值就是去掉全部 $u$ 导数后的值。若分母可能为零，则用正窗逼近，或直接用交叉相乘后的形式。

## 容量取系数

在 (5) 令 $F=\sum_{j\le m} t_j\delta_{y_j}$，在 (6) 只给未冻结的 $m-1$ 枚作同样替换。允许其中一枚是任意非负内窗。左分子是非负系数齐次式，右边的线性式乘左分母是同次数的实稳定齐次式。分母在 $F$ 上的稳定性同上，先固定正源上规定的各个导数即可。依[齐次稳定式的容量界](../frequency/permanent.md)，若这样的右边在正象限上支配左边，就也以至多 $e^m$ 的损失支配所有变量各一次的系数。
具体地，左边系数不超过右边除以 $\prod t_j$ 在正象限内的下确界。所引容量界将该下确界换为右侧系数的 $m^m/m!$ 倍或 $(m-1)^{m-1}/(m-1)!$ 倍。

应用于 (5)，先取 $m=n$，再取 $m=n+1$ 并新增一枚 $f$。去掉正源的公共阶乘后分别得到
$$
  \begin{aligned}
    \chi_2(S)&\le K C^n\frac{h\sqrt g}{W}
                            \sum_{j\in S}\chi_1(S-j),\\
    \chi_2(S+f)&\le K C^n\frac{h\sqrt g}{W}
                   \left[ |f|\chi_1(S)+\sum_{j\in S}\chi_1(S-j+f)\right] .
  \end{aligned}
$$
用 (3)、(4) 及 $|f|\lesssim D/\sqrt g$，得到 (2) 前两行。

末行取 (6)，先冻结新增的 $y_j$。线性式选到表 $S$ 的原编号 $j$ 时，系数是 $b/g$。选到别的编号 $k$ 时，$\chi_1$ 留下两枚 $y_j$，即使 $y_k=y_j$ 也可按编号保留这两枚。因 $b/g$ 有固定上界，
$$
         \chi_2(S+y_j)\le K C^n\frac{h\sqrt g}{W}
           \left[\frac b g\chi_1(S)
                    +\sum_{k\ne j}\chi_1(S-k+y_j)\right] .
$$
再用 (3)、(4) 即证。这里必须先冻结重复的一枚，若仅用 (5) 则取到被重复位置时会漏掉 $b/g$。
