# 同侧两枚 Laplace 窗和另一侧任意起窗

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态。先取偶周期盒热力学极限。本页使用[单侧平移展开](../plateau/spread.md)，允许所有固定有限 $N\ge2$。无需假设 W、磁轴值下界或二荷纪录。

## 结论

用[紧支 Laplace 插入](../plateau/border.md)的二进尺度 $R$、$L=-\Delta_{\rm lat}$、$e_R,d_R$，写 $\eta_R^2=e_R^2+d_R$。允许按固定的几何常数扩大 $d_R$ 的盒与高度、缩小 $e_R$ 的轴向间隙。由[二点能量](../summable/laplacian.md)和[磁四阶可和](../summable/window.md)有 $\sum_j\eta_{2^j}^2<\infty$。写 $z=s^1+\mathrm i s^2,\ V(i,j)=\langle z_i\bar z_j\rangle$。

设一张坐标镜面将某个 $C R$ 盒内的两组窗分开，各留至少 $cR$ 间隙，$C,c>0$ 固定。一侧取
$$
        W=\sqrt R\,p,\qquad p\text{ 为任意格点概率，允许单点} .
$$
另一侧取实窗 $D=L\phi$，势也在该侧且满足同样的盒与间隙条件，
$$
                     \|\phi\|_1\le C R^{5/2},\qquad
                  \|D\|_\infty\le C R^{-5/2}.
$$
则
$$
  \boxed{\qquad
       |\langle z_W^2\bar z_D^2\rangle|\le C'\eta_R^2 .
       \qquad}                                                      \tag{1}
$$
即用未作 $\sqrt R$ 放大的 $p$ 和 $\sqrt R\,D$ 的原规范也有同一上界。两侧分别极化，允许不同 $p,p'$ 及不同 $D,D'$，只须保留共同的镜面和间隙。可以对两组作相应范数有界的有号线性组合。这里未除以任何趋零的二荷振幅。

## 单枚点腿与体积腿的混合反射

取半整坐标镜面，若需移动一格可缩小间隙常数。将 $D$ 镜回 $W$ 侧记为 $D_0$。按[实横场割缝](../plateau/seamfield.md#平面副本与实高斯变量)的净二荷表，记 $A_\lambda(f,h)$ 为本侧两枚正腿积分，以下 $\|\cdot\|$ 和积分均按该缝测度，省去 $\lambda$。故
$$
      \int A(f,h)A(g,k)=\langle z_f z_h\bar z_{\theta g}\bar z_{\theta k}\rangle .
$$
$\theta$ 表格点位置镜射。各式可先在充分大的有限偶周期盒证明，范数上界取盒长的上极限。每个 $R$ 下只涉及有限位置，可在上确界前先取极限。

取[正的调和平滑](../plateau/edgeplane.md#正的格点平滑)，在 $p$ 的每个起点周围用半径为足够小固定比例 $R$ 的出盒平均，再按 $p$ 混合，乘 $\sqrt R$ 得 $U$。于是
$$
       W-U=L\psi,\quad
        \|\psi\|_1\lesssim R^{5/2},\qquad
        \|U\|_\infty\lesssim R^{-5/2}.
$$
支撑和镜面之间仍有固定比例间隙。取非负光滑体积窗 $q$ 使 $q\ge U, |D_0|$，高度 $\lesssim R^{-5/2}$，支撑在本侧同一几何条件的盒中。可另加一小窗使其非零。

先证
$$
       \boxed{\qquad \|A(W,q)-A(U,q)\|^2\lesssim \eta_R^2 .\qquad}  \tag{2}
$$
这正是[单侧平移展开](../plateau/spread.md)的混合反射界。可逐个起点应用，再用 $p$ 平均时的三角不等式。$q$ 取共同的固定光滑包络，取值不需要跟随起点。这里是唯一一处同时出现格点腿和体积腿的反射平方。

其余只需要体积窗。由反射内积，
$$
      \int A(D_0,q)^2\lesssim\eta_R^2,\qquad
      \left|\int A(q,q) A(D_0,D_0)\right|\lesssim\eta_R^2 .         \tag{3}
$$
确实两式的四阶累积量均为 $O(d_R)$，由[四窗上界 (1)](../summable/average.md#两对变量的正性)。两点积中每对都跨镜面，因同侧皆同号。按[跨面 Laplace 能量](../summable/laplacian.md#离开原点的界)，$V(D_0,\theta D_0)=O(e_R^2)$，因两份势的一次范数乘积至多 $C R^5$，且 $V(q,\theta q)=O(1)$。两点 Cauchy 即得 (3)。

## 逐缝比较

在每张净二荷记录上，平面标签的系数非负，$A(q,q)>0$。由[逐缝二荷锥 (2)](../plateau/seamfield.md#每张缝的二荷锥)，有
$$
 \begin{aligned}
        A(W,W)&\le A(W,q)^2/A(q,q),\\
        A(q,q) A(D_0,D_0)&\le A(q,D_0)^2 .
 \end{aligned}
$$
第二式只控制有号项的一侧。先用 $|x|=2x_+-x$ 及 (3) 就得到
$$
     \int A(q,q)|A(D_0,D_0)|
       \le 2\int A(q,D_0)^2-\int A(q,q)A(D_0,D_0)
       \lesssim\eta_R^2 .                                          \tag{4}
$$
另一方面，$|A(D_0,D_0)|\le A(q,q)$ 及 $0\le A(U,q)\le A(q,q)$。因此
$$
 \begin{aligned}
   |\langle z_W^2\bar z_D^2\rangle|
     &\le \int A(W,W)|A(D_0,D_0)|\\
     &\le 2\int A(q,q)|A(D_0,D_0)|
                           +2\|A(W,q)-A(U,q)\|^2\lesssim\eta_R^2 .
 \end{aligned}
$$
这同时给出保留该割缝任意有界筛选的上界。$W$ 的极化只用两个概率窗的平均，$D$ 的极化则用和与差。若保留筛选，须在同一割缝上使用两种极化。

## 允许给一枚普通窗乘权

在同一表上还可保留 $W$ 侧的一份有界筛选并用任意两个体积窗 $u,v$，令 $q$ 同时控制它们的模。此时由 (2)–(4) 与逐项支配，
$$
 \begin{aligned}
    \int |A(W,u) A(D_0,D_0)|
       &\le \int A(q,q)|A(D_0,D_0)|\\
       &\quad+\|A(W,q)-A(U,q)\|
                        \left(\int A(q,q)|A(D_0,D_0)|\right)^{1/2}
                 \lesssim\eta_R^2,\\
    \int |A(W,q)-A(U,q)|\, |A(D_0,v)|
       &\lesssim\eta_R^2 .
 \end{aligned}
$$
第二式只用混合反射界及 (3) 的第一式，把其中 $q$ 改为 $v$。第一式的筛选同样指整缝的函数。未证明可以在割缝一侧任意改动 Gibbs 权而保持反射界。

## 覆盖整个环带

设 $p$ 是支在 $|x|\le aR$ 的格点概率，$D=L\phi$，$\phi$ 支在 $2aR\le|x|\le C R$，满足
$$
         \|\phi\|_\infty+R\|\nabla_{\rm lat}\phi\|_\infty+
                     R^2\|L\phi\|_\infty\le C R^{-1/2}.
$$
在 $W=\sqrt R\,p$ 的规范下有
$$
 \boxed{\quad
         |V(W,D)|\lesssim e_R,\qquad
          |\langle z_W^2\bar z_D^2\rangle|\lesssim\eta_R^2 .
        \quad}                                                      \tag{5}
$$
取六个方向的光滑非负分割，把 $\phi$ 分为有限个 $\phi_j$，每个支撑由一张坐标面与 $p$ 隔开且间隙至少 $c_aR$。确实 $2/\sqrt3>1$。各 $D_j=L\phi_j$ 均满足 (1) 的条件。$V(W,D_j)$ 用相应面的 Cauchy，$W$ 的反射平方有界，$D_j$ 的为 $O(e_R^2)$。由[固定一组同号源的二阶符号](../reconnect/trace.md#只用非负的固定正荷源)，
$$
        Q_W(u,v)=V(W,u)V(W,v)-\tfrac12\langle z_W^2\bar z_u\bar z_v\rangle
$$
对所有实窗半正定。故 $Q_W(D_j,D_j)\lesssim\eta_R^2$ 推出 $Q_W(D,D)\lesssim\eta_R^2$，再换回二点积得 (5)。这一步允许任意两侧的分量混合，未在不同割缝上同时保留筛选。若 $p$ 为有号窗且绝对权和有界，最后对正负部分极化即可。也可给 $D$ 取两枚同层窗再极化。
