# 真角壁两侧的量子切口

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。使用[穿过平面的条件信息密度指数矩](../surplus/seam.md)、[删边比较 (9)](../../ising-ii/annulus/twist.md#任意记录与删边集合)和标准柱曲率 H。下述变分法控制[对角积分 (2)](../entropy/collar.md#用经典总变差和单个对角积分估计尾熵)。不要求 W。证明先对量子切口的两个方向取范数，再将损失写成另一份经典律下的信息。该律的局部平均可用稍大方片的同一对角积分控制。

## 结论

设 $Q_r=[-r,r]^3\cap\mathbb Z^3$，$\Pi=\{x_3=0\}$，$D_r=Q_r\cap\Pi$，$1\le h,\ 2h\le l$。取关于 $\Pi$ 反射对称的有限自由图 $G$，含完整的 $Q_l$，外部允许删弱。$X$ 为 $D_h$ 的真角，$Z$ 为其余中面真角，$S,T$ 是在上开半空间及其镜像读取的真角，均距中心至少 $l$，坐标按反射识别。可取整个开上半空间中满足距离条件的点及其镜像。所有密度按各点 Haar 概率的乘积。记
$$
 \mathcal C_h(G)^2
   =\int dz\left(\int ds\sqrt{p_G(Z=z,S=s,T=s)}\right)^2 .
$$
两个半壁值相同只用于密度取值，没有条件化到一个正概率的对角事件。有限图上总取严格正的连续版本。则
$$
       \boxed{\qquad 1\le\mathcal C_h(G)^2\le C .\qquad}             \tag{1}
$$
常数不依赖真角记录的大小。特别地，[整数切口 (1)](../energy/band.md#整数插入的欧氏块) $Z_{D_h}(A)$ 对应 $D_h$ 上任意连续有限秩核 $A$，算子范数按片内 Haar 空间取值。用[内核预测单位](../screen/crossbox.md)有
$$
     \boxed{\qquad
         m_l(Z_{D_h}(A))
         =E^{\rm free}_{Q_{4l}}
                |E[Z_{D_h}(A)\mid \partial Q_l]|
                            \le C\|A\|,\qquad l\ge 2h .
             \qquad}                                                \tag{2}
$$
所有常数与秩无关。此处零面既可作时间面，也可用任意格轴方向。有限秩限制只为把切口写成普通局部函数，下面的两侧积分本身适用于全部有界量子算子。

为见 (2)，用 $G=Q_{4l}$、$S,T$ 为 $\partial Q_l$ 的开上、下半份，写
$$
       a_s(x,z)=\sqrt{p_G(x,z)}\,p_G(s\mid x,z),\qquad
       f_z(s)=\|a_s(\cdot,z)\|_{L^2(dx)},\qquad
       F_z=\int f_z(s)\,ds .
$$
给定中面，上下半图独立且同律，故 $f_z(s)^2=p_G(z,s,s)$，并有 $\int F_z^2 dz=\mathcal C_h(G)^2$。切口使上半图的片内输入改用另一份变量，中面水平权一分为二。于是对任意读数 $V=V(z,s,t)$，
$$
   E_G[Z_{D_h}(A)V]
       =\int V(z,s,t)\,
                 \langle a_t(\cdot,z), A a_s(\cdot,z)\rangle\,dz\,ds\,dt.
$$
$V$ 模至多一时，右侧模至多 $\|A\|\,\mathcal C_h(G)^2$，允许 $A$ 按 $z$ 选取且有共同范数上界。取壁上预测的对偶测试得 (2)。事实上估计还上盖随 $z,s,t$ 选择的核在右侧积分中的绝对值总和。


## 变分律

以下暂用 $r$ 代替 $h$，$X,Z$ 的分割按 $D_r$ 移动，$S,T$ 保持不动。反射对称保留，已允许内层删弱。置 $g_r(G)=\log\mathcal C_r(G)^2$。由 $\int a_s(x,z)\,ds=\sqrt{p_G(x,z)}$ 及三角不等式，$g_r(G)\ge0$。另有
$$
                             g_r(G)\le C r^2,                       \tag{3}
$$
因为给定 $z$ 后把片内取值由 $x$ 改成任意 $x'$ 时，上半图只有出片的 $O(r^2)$ 条竖边改变，故 $p_G(s\mid x,z)\le e^{Cr^2}p_G(s\mid x',z)$。对 $x'$ 按真实条件律平均，得 $f_z(s)\le e^{Cr^2}\sqrt{p_G(z)}p_G(s\mid z)$。这个粗界允许 $l$ 及外图任意大。

在 $z,s,x$ 上定义概率律 $q$，
$$
    q(z)=F_z^2/\mathcal C_r(G)^2,\qquad
    q(s\mid z)=f_z(s)/F_z,\qquad
    q(x\mid z,s)=a_s(x,z)^2/f_z(s)^2 .
$$
最后一份条件律正是原图在 $Z=z,S=T=s$ 下的片内律。并按原图给定这三个条件后的核生成其余变量。于是有
$$
                      g_r(G)\le I_q(X:S\mid Z).                    \tag{4}
$$
确实，由定义
$$
     E_{q(ds\mid z)}\sqrt{q(x\mid z,s)}
                          =\sqrt{p_G(x,z)}/F_z .
$$
将此式乘 $\sqrt{q(x\mid z)}$ 并积分 $dx\,q(dz)$，Cauchy 给出
$$
   \exp[-I_q(X:S\mid Z)/2]
      \le E_q\sqrt{q(X\mid Z)/q(X\mid Z,S)}
      \le \left(\int q(dz)\frac{p_G(z)}{F_z^2}\right)^{1/2}
      =1/\mathcal C_r(G) .
$$
第一步为 Jensen。这证明 (4)，没有用对角加权律的相关不等式。

## 稍大方片与局部信息

取整数 $b\ge1$，$r+4b<l$，只要求 $G$ 在 $Q_{r+4b}\setminus Q_r$ 这段中完整。令
$$
       U=s_{\partial Q_{r+b}},\qquad
       J=s_{(D_{r+b-1}\setminus D_r)},\qquad
       Z'=s_{\Pi\setminus D_{r+4b}} .
$$
图外格点照例略去。删去出 $Q_{r+2b}$ 的全部跨边，记所得图为 $G'$，其内侧自由分支的律为 $\nu$，保留内侧已有的一切删弱。$U$ 及 $J$ 给定后，$X$ 的条件律在 $q$ 中与在 $\nu$ 中相同。更精确地，
$$
              q(dx\mid Z,S,U)=\nu(dx\mid J,U).
$$
这是从 $q(dx\mid Z,S)$ 的原图条件表示及 $U$ 的分隔得到的。$J$ 只用 $Z$，用 $\nu(dx\mid J)$ 作试验先验得
$$
 \begin{aligned}
        g_r(G)&\le I_q(X:S,U\mid Z)\le E_q i_\nu,\\
        i_\nu&=\log\frac{\nu(X\mid J,U)}{\nu(X\mid J)} .
 \end{aligned}                                                       \tag{5}
$$
第二个不等式的差恰是 $q(dx\mid Z)$ 相对试验先验的平均相对熵。注意 $i_\nu$ 是删后自由图的条件信息密度，不在 $q$ 下计算密度本身。

对任意非负 $W=W(X,J,U)$，有
$$
        E_q W \le
              e^{C(r/b)^2}
                 \frac{\mathcal C_{r+4b}(G')}{\mathcal C_r(G)}
                                               \,\|W\|_{L^2(\nu)} .
                                                                    \tag{6}
$$
此处及下文取 $b\le r$。证法如下。记 $p_G(z,s,s;W^2)$ 为 $Z,S,T$ 在 $W^2$ 加权下的未归一密度在对角处的值。先在 $q$ 中给定 $z,s$，用二阶均值上界，随后对 $z$ 作 Cauchy，有
$$
   E_q W
       \le \frac1{\mathcal C_r(G)}
         \left[\int dz
            \left(\int ds\sqrt{p_G(z,s,s;W^2)}\right)^2\right]^{1/2}.
$$
把内平方展开为 $s,t$ 两次积分，在 $Z$ 相比 $Z'$ 多出的变量上作 Cauchy，方括号不超过
$$
         \int dz'
            \left(\int ds\sqrt{p_G(z',s,s;W^2)}\right)^2 .
$$
这一步为删边留出了完整间隔。$X,J,U,Z',S,T$ 都离切口有至少 $b$ 的间隙，切口用 $O((r/b)^2)$ 个边长 $c b$ 的小片覆盖。由[有限比例分片删边 (4)](../entropy/nearly.md#原格上的权与代价)逐片恢复，固定小 $b$ 直接按边数计，得到
$$
             p_G(z',s,s;W^2)
                   \le e^{C(r/b)^2}\nu(W^2)\,p_{G'}(z',s,s).
$$
这使用的是全部所读点的联合密度逐值上界，故在对角也可用。$G'$ 下外角与 $W$ 独立，且 $Z'$ 已恰是下一次方片所需的全部面外角。代入即得 (6)。


由[条件信息指数矩 (1)](../surplus/seam.md)，有绝对的 $\lambda>0$ 使
$$
                 E_\nu e^{2\lambda i_\nu}
                                    \le \exp(C(r/b)^2).
$$
内端在 $Q_r$，外端在 $\partial Q_{r+b}$，预读集 $J$ 在同一张中面。删后 $\nu$ 的中间间隙完整，内端是否曾经被删弱无关。于是 (5)、Jensen 及 (6) 取 $W=e^{\lambda i_\nu}$ 给出
$$
        (1+2\lambda)g_r(G)
                        \le g_{r+4b}(G')+C(r/b)^2.                 \tag{7}
$$
关键在于 (6) 的分母恰是需要控制的积分本身，因而 (7) 有严格收缩。

## 递推

从 $r_0=h,\ G_0=G$ 起，令
$$
        b_j=\left\lfloor\frac h{64(j+1)^2}\right\rfloor,\qquad
                 r_{j+1}=r_j+4b_j .
$$
当 $b_j\ge1$ 时由 (7) 取 $G_{j+1}=G'_j$。所有半径小于 $3h/2$，上一步的切口已严格在本次内端之内，故 (7) 在每一步都成立。这里始终使用同一组 $S,T$。令 $n$ 为首次 $b_n=0$ 的指标，$\rho=(1+2\lambda)^{-1}<1$，则由 (3)
$$
       g_h(G)
          \le C\sum_{j<n}\rho^j(j+1)^4+C h^2\rho^n\le C' .
$$
用到 $n\ge c\sqrt h-1$。这完成 (1)–(2)。更小的固定比 $l/h>1$ 可相应缩小步长，常数依赖比值的下界。对全格自由态，固定有限真角记录后可先在充分大的反射自由盒作估计。有限核的普通切口配对可直接取自由极限。增加有限外记录用条件期望鞅，(2) 本身只在 $Q_{4l}$ 的有限图定义。
