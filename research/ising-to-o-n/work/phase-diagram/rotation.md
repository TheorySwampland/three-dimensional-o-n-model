# Q1　纯态间的平方振幅单调耦合

取 $N\ge3$，固定逆温 $\beta>0$，写 $m=m_*(\beta)$。令 $X,Y$ 为两条正交坐标，取方向
$$
                v_\phi=e_X\sin\phi+e_Y\cos\phi,\quad
                         0\le\phi\le\pi/2 .
$$
按[球面分类](../continuity/sphere.md)，记磁化向量 $m v_\phi$ 的平移遍历态为 $\nu_\phi$。记 $q_i=X_i^2,\ p_i=Y_i^2$，$w$ 为其余各分量的平方记录。以下 $M_i(\beta,\sqrt q)$ 表示[全格正边界读数](trim.md)，包含本点的振幅因子。

## 一　结论

可以在一个平移不变的概率空间同时实现所有 $\phi$ 的 $(q(\phi),p(\phi),w(\phi))$，每个角的全格联合律正是 $\nu_\phi$ 下的平方记录律。几乎处处各个 $w_i$ 及 $q_i+p_i$ 沿整条路径不变，$q_i$ 非降，且
$$
 \boxed{\quad
 q_i(\psi)-q_i(\phi)=2\int_\phi^\psi
           M_i(\beta,\sqrt{q(t)})M_i(\beta,\sqrt{p(t)})\,dt .
 \quad}                                                            \tag{1}
$$
特别对 $0\le\phi\le\psi\le\pi/2$，
$$
 \begin{aligned}
       q_i(\phi)&\le q_i(\psi)\le e^{12\beta(\psi-\phi)} q_i(\phi),\\
       p_i(\psi)&\le p_i(\phi)\le e^{12\beta(\psi-\phi)} p_i(\psi).
 \end{aligned}                                                     \tag{2}
$$
令 $a=\nu_{\pi/2}(X_0^2-Y_0^2)$，则
$$
       \mathbb E|q_i(\psi)-q_i(\phi)|
                    =a(\sin^2\psi-\sin^2\phi).                       \tag{3}
$$
这也是任意耦合中单点绝对误差的最小值，因均值之差已给同一下界。直接对一份自旋整体转动通常不满足 (2)。

## 二　条件符号给出速度

记 $\mathcal A$ 为全格所有坐标绝对值生成的域。给定 $\mathcal A$ 后，各坐标符号的联合规格是互不作用的铁磁 Ising 层。其正极限是各层正极限的直积。实际条件测度由这个最大测度随机支配，因在有限盒中不论外部符号如何都可提高到全正。这一步本身没有预设不同层在无限体积条件律下独立。

对任一坐标 $Z$，实际磁化非负，而
$$
             \mathbb E_{\nu_\phi} M_i(\beta,|Z|)
                        =m(v_\phi)_Z=\nu_\phi(Z_i)
$$
由[正边界恢复式 (3)](trim.md)得到。上面的随机支配因而逐点取等。各点各分量振幅几乎处处正，故有序耦合中所有符号几乎处处相同。于是联合条件律就是上述直积。特别地
$$
 b_i(q,p):=2\mathbb E_{\nu_\phi}(X_iY_i\mid\mathcal A)
                =2 M_i(\beta,\sqrt q)M_i(\beta,\sqrt p).            \tag{4}
$$
右端作为记录函数没有显式的 $\phi$。按单点条件场界，
$$
        0\le M_i(\beta,\sqrt q)
            \le\sqrt{q_i}\tanh(6\beta\sqrt{q_i})\le6\beta q_i .
$$
故 $0\le b_i\le12\beta\min(q_i,p_i)$，且 $b_i\le2\sqrt{q_i p_i}\le1$。

## 三　先在有限坐标上构造路径

取有限点集 $D$，记其全部平方记录为 $z_D$，边缘律为 $\lambda_{\phi,D}$，置
$$
 b_i^D(\phi,z_D)=2\mathbb E_{\nu_\phi}(X_iY_i\mid z_D),
                                  \qquad i\in D .
$$
这个速度沿 $q_i$ 增加、$p_i$ 减少，其他坐标不动。它是 (4) 的条件均值，也满足同样上下界。

说明有限维正则性。原态在 $D$ 的自旋边缘相对球面乘积有光滑严格正密度。由 DLR，将有限盒的指数权除以条件配分后在外部积分即可，所有固定阶导数对外部自旋一致有界。角度依赖由同一份边缘密度整体旋转给出。平方记录在各单纯形内部的密度是公共 Dirichlet 密度乘上各组符号对应的光滑正权之和。故 $b_i^D$ 可取内部光滑版本，用相同符号求和的比值表示，并且连续延拓到闭单纯形，分母正。由全支撑，速度界处处成立。

对光滑测试 $f$，整体旋转给
$$
 \frac d{d\phi}\int f\,d\lambda_{\phi,D}
   =\int \sum_{i\in D}
       b_i^D(\phi,z_D)(\partial_{q_i}-\partial_{p_i}) f
                                                \,d\lambda_{\phi,D}. \tag{5}
$$
导数沿单纯形切向。对 $\dot q_i=b_i^D,\ \dot p_i=-b_i^D$ 解常微分方程。由速度界，任一内部点沿正反时间走有限角度都留在内部，因 $q_i,p_i$ 至少保留原值的 $e^{-12\beta|\Delta\phi|}$ 倍。流在内部唯一。用沿流倒推的紧支撑光滑测试代入 (5)，其支撑仍在内部紧集，故从 $\lambda_{0,D}$ 出发的流在每个角恰有边缘 $\lambda_{\phi,D}$。沿路径积分即得 (2)。

## 四　无限格的速度识别

取 $D=[-n,n]^3$，把盒外路径补成任意常数记录，再把路径律按 $[-\lfloor n/2\rfloor,\lfloor n/2\rfloor]^3$ 的平移作均匀平均。各坐标一 Lipschitz，故可在逐坐标一致收敛的拓扑取弱极限。极限平移不变，所有固定角的有限维边缘都正确，(2) 也保留。

式 (1) 的右端可能不连续。对固定 $i$，取 $B_l=i+[-l,l]^3$，令
$$
   e_l(t)=\mathbb E_{\nu_t}|b_i-b_i^{B_l}(t,z_{B_l})|,
$$
其中本节 $\nu_t$ 的下标仍为角度。由条件期望收敛，$\int_0^{\pi/2}e_l(t)\,dt\to0$。当平移后的大盒 $D'$ 包含 $B_l$ 时，塔性质和 Jensen 给
$$
  \mathbb E_{\nu_t}|b_i^{D'}(t,z_{D'})-b_i^{B_l}(t,z_{B_l})|
                                              \le e_l(t).
$$
所以把 (1) 的速度换成 $b_i^{B_l}$，在所有充分大的有限路径律下，等式两端差的绝对值的期望至多 $\int e_l$。换后的泛函连续有界，故在极限仍有此界。极限路径每个角的边缘正确，把 $b_i^{B_l}$ 换回 $b_i$ 只再损失 $\int e_l$。令 $l\to\infty$，先在可数稠密角上，再由积分的连续性得 (1)。最后由 $\nu_0$ 的反射对称性，$\nu_\phi(q_i)=\nu_0(q_i)+a\sin^2\phi$，结合单调性得 (3)。

## 五　对固定记录变温的直接推论

对任意 $\theta>\beta$，令
$$
          \phi_*=\min\{\pi/2,\ \log(\theta/\beta)/(12\beta)\}.
$$
原纯横向记录 $q(0)$ 满足
$$
 \boxed{\quad
     \mathbb E M_i(\theta,\sqrt{q(0)})\ \ge\
              \sqrt{\beta/\theta}\,m\sin\phi_* .
 \quad}                                                            \tag{6}
$$
事实上 (2) 给出 $\theta q(0)\ge\beta q(\phi_*)$。把平方振幅与逆温相乘后，符号耦合就是两点缩放振幅之积。符号 Griffiths 不等式逐点比较正边界磁化，故更有几乎处处的比较
$$
          \sqrt\theta M_i(\theta,\sqrt{q(0)})
                \ge\sqrt\beta M_i(\beta,\sqrt{q(\phi_*)}).
$$
取期望即得 (6)。同理比较任意有限个缩放纵分量的非负整次乘积在正符号极限下的均值，包括偶数次幂。另一方面在 $\beta$ 原温度下，(4) 在初始角几乎处处为零。若 $m>0$ 则 (3) 的 $a\ge m^4>0$，见[闭环式 (2)](loop.md)，所以 (1) 确实存在从零初速度出发的非常值解。

当 $m>0$ 时还有一个局部阈值结论。给定上面同一份路径，以 $t_c(\phi)$ 记使全格正极限 $M_0(t,\sqrt{q(\phi)})$ 严格为正的逆温下确界。几乎处处同时有
$$
        t_c(0)=\beta,\qquad
        e^{-12\beta(\psi-\phi)}t_c(\phi)
                      \le t_c(\psi)\le t_c(\phi)
                   \qquad(0\le\phi\le\psi\le\pi/2).                \tag{7}
$$
第一式用 (6) 及[振幅临界点](trim.md)。具体地在每一固定 $\theta>\beta$，事件某点正磁化有正概率，故由遍历性概率为一，且全格耦合严格正，正磁化沿任意有限路传递。这最后一步用符号 Griffiths 对 $\sigma_x\sigma_y$ 和 $\sigma_y$，再保留边 $xy$ 本身的 $\tanh$ 下界即可。对可数稠密温度同时使用。余下两式直接用 (2) 和缩放后符号单调性。

若发生重入，$\theta$ 的真实记录必须使原先在 (6) 中已为正的正边界磁化消失。在单点层面，目标无序时 $X_i^2$ 的边缘恰为球面均匀先验的投影，而该分布随机支配 $q_i(0)$。因为把原态方向均匀混合也给出相同的单点先验，且由 (2)，各方向的整个 $X^2$ 记录都支配纯横向记录（利用坐标反射与绕 $X$ 的旋转）。这个混合态在多个点上的记录律仍对应原来的 $\beta$。从单点结论到目标温度的全格联合比较仍有缺口。
