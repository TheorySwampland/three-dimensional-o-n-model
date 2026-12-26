# 真实磁通的复源内区与四次修正

**研究推导，待复核。** 接[定剂量二次区](pulse.md)与[小磁源的四次项](weak-field.md)。固定稳定区内的一份连续真空，$F$ 为实光滑紧支向量，$F_L=F(\cdot/L)$，$C=e^2/(4\pi^2)$，$X_L=J(F_L)$，$V_L=\operatorname{Var}_0 X_L$。以下的 $G=F_L$ 等记号均指物理测试，$\phi(G)=E_0 e^{iJ(G)}$。

## 结论

将 $F$ 归一至上确界至多一，导数及支撑按[脉冲结论 (1)](pulse.md#结论)固定。令 $s_* = b_*/(d g\ell^3)$，$g=e\sqrt d,\ \ell=-\log g$。存在 $u_*>0$ 使在
$$
                    |\Re z|<s_*,\qquad |\Im z|<u_*
$$
的每个紧子集，充分大 $L$ 后 $E_0 e^{z X_L}$ 无零，且
$$
    \boxed{\quad
      \log E_0 e^{z X_L}=
                \tfrac12 z^2 V_L+
          \frac{z^4 a_4}{24 L}\int|\operatorname{curl}F|^4+o(L^{-1}).
          \quad}                                                  \tag{1}
$$
对数取原点为零的一支，余项包括任意固定阶导数，同一 $a_4$ 如[弱场公式](weak-field.md#结论)。本页只需有一段固定正的虚半宽。其大小不必与实半宽同阶。多窗时在每个固定有限维测试空间的相应原点邻域也成立，用同一范数球统一各步常数。

## 虚源的凸函数

由[对偶角公式 (2)](../lattice/maxwell.md)将格点 $e^{-c\|u\|^2/2}$ 提出，余项为一份实随机向量的矩母函数。故取连续极限后
$$
            \phi(G)>0,\qquad
            P(G):=\log\phi(G)+\tfrac12 C\|G\|_2^2
                         \text{ 凸},\qquad 0\le P(G)\le\tfrac12 C\|G\|_2^2 .
                                                                    \tag{2}
$$
$L^2$ 逼近即将此式传至全体 $L^2$ 测试。$P$ 在半径 $R$ 的球中有 $O(CR)$ 的 Lipschitz 界，沿任一方向比较差商即可。$P(G)$ 减去纵向确定二次项也满足 (2) 中的凸性，用 $G\mapsto P_TG$ 即可。另一个有用式为
$$
   \left|\sqrt{-\log\phi(G)}-\sqrt{-\log\phi(H)}\right|
                        \le\sqrt{C/2}\,\|P_T(G-H)\|_2 .           \tag{3}
$$
在二者张成的平面上取 (2) 的支撑线。若 $f=-\log\phi$，对固定 $G$ 有 $0\le f(G+U)\le f(G)+\ell_G(U)+C\|P_TU\|^2/2$，右端对所有 $U$ 非负，故 $|\ell_G(U)|\le \sqrt{2C f(G)}\|P_T U\|$。交换两端即得 (3)。

## 平移所有粗格原点

证明在固定小 $|u|\le u_*$ 有
$$
                  \log\phi(uF_L)+\tfrac12u^2 V_L\le C_F/L .
                                                                    \tag{4}
$$
只估一张粗格和细格的投影差，用 (3) 通常在右端还损失常数阶。下面按平移平均消去这个损失。

将[末层线平均](weak-field.md#由粗面逼近细面模去一个梯度)传连续。对末格原点 $\theta\in[0,d)^3$，第 $i$ 分量用站点集
$$
       a=d x+\theta+\delta^i,\quad
       x\in\mathbb Z^3,\qquad
       \delta_i^i=d/2,\quad\delta^i_j=d\quad(j\ne i).
$$
在这些点采样 $H_i$，沿法向 $i$ 以中心阶梯宽 $d$ 插值，两个横坐标按线性帐篷插值，相乘后对所有站求和，记合成表 $\mathcal B_\theta H$。即使用核
$$
          \mathbf1_{\{|y_i-a_i|<d/2\}}
                   \prod_{j\ne i}(1-|y_j-a_j|/d)_+ .
$$
零测边界任取。此式来自细格转置表的逐点极限，见[末层面模板](../diagonal/projection.md#两次极限)。原点 $\theta$ 可直接用连续平移协变。对幅度小、支撑半径 $O(L)$、导数如伸缩光滑窗的 $H$，有
$$
   \left|\log\phi(\mathcal B_\theta H)
           +\tfrac12\operatorname{Var} J(\mathcal B_\theta H)\right|
                                                \le C_H/L .       \tag{5}
$$
确实[末层多项式 (1)](gas.md#结论)的证明直接允许把各 $w$ 换为 $i w$，只用 $|w|$ 与绝对积分，$k=4$ 时取对数实部即得。固定 $L,\theta$ 先在原层送体积再去格距，实际真面模板的采样误差由 Maxwell 界控制。选 $u_*$ 小使后面的 $H$ 一致位于所需幅度内。

均匀平均 $\theta$ 时 $\mathcal B_\theta$ 是卷积，核在法向为宽 $d$ 的均匀密度，横向分别为归一帐篷密度。二阶矩的一半在法向为 $d^2/24$，横向为 $d^2/12$，记为 $a_{ij}$，$i$ 是分量，$j$ 是差分方向。用
$$
        H_i=u\Big((F_L)_i-\sum_j a_{ij}\partial_j^2(F_L)_i\Big),
   \qquad Y_\theta=\mathcal B_\theta H,\quad \bar Y=E_\theta Y_\theta .
$$
偶核 Taylor 至四阶给
$$
       \|\bar Y-uF_L\|_2\le C_F L^{-5/2},\qquad
       \sup_\theta\|P_T(Y_\theta-uF_L)\|_2\le C_F L^{-1/2}.
                                                                    \tag{6}
$$
第二式也可直接计算。横向仿射插值精确，法向一阶误差是胞内中心偏差乘 $\partial_i H_i$，中心偏差有 $O(d^2)$ 的周期原函数。减去这些原函数分别乘 $\partial_i H_i$ 后求和的梯度，余下逐点 $O_F(L^{-2})$。这正是[离散阶梯原函数](weak-field.md#由粗面逼近细面模去一个梯度)的连续版本。

对
$$
        R(G)=\log\phi(G)+\tfrac12\operatorname{Var} J(G)
$$
用 (2) 于横向投影，得到
$$
 R(\bar Y)\le E_\theta R(Y_\theta)
                     +\tfrac12 C E_\theta\|P_T(Y_\theta-\bar Y)\|_2^2.
$$
由 (5)–(6) 得右侧为 $O_F(L^{-1})$。再由 (2) 及方差上界，$R$ 的 Lipschitz 常数在所用球上至多 $C_F L^{3/2}$，故从 $\bar Y$ 换回 $uF_L$ 的误差也是 $O_F(L^{-1})$，即 (4)。关键是只对**平移平均后**的测试使用这个较粗的 Lipschitz 常数。

## 实源与虚源相遇

记 $B_L(z)= E_0 e^{zX_L} e^{-z^2 V_L/2}$。由[实倾斜与虚频率的 Gram 比较](../current/gram.md#同一正型的三个读法)，
$$
                 |B_L(s+iu)|\le B_L(s)\,\phi(uF_L)e^{u^2 V_L/2}
                             \le \exp(C_F/L)
$$
在所给矩形成立，末步使用 (4) 与[较大实区 (2)](pulse.md#结论)。实部有下界的全纯函数 $L(1-B_L)$ 在每个紧子集上有界。具体地给它加一个固定大常数使实部为正，在原点为同一常数，作右半平面到圆盘的分式变换后沿有限条相交小圆盘用 Schwarz 引理即可。故 $L(B_L-1)$ 是正常族。在小实区间由[弱场四阶式](weak-field.md#结论)及 $V_L$ 的二阶展开，任何极限都等于 (1) 的四次系数多项式。解析唯一性与 Cauchy 给全紧集一致及导数收敛。$B_L=1+O(L^{-1})$ 也给无零与对数版本。

上述论证只在非零振幅的长波区建立局部复管。没有排除矩母函数在区间外有零点，也没有令 $e\to0$ 与 $L\to\infty$ 无条件同步。

## 虚方向的任意固定宽度

由[纯虚源不限制幅度](gas.md#纯虚源只需变化量小)，(5) 对任意固定上界 $U$ 下的 $|u|\le U$ 均成立。只需令 $L$ 足够大，保持 $\omega\le r_4$。因此 (4)、正常族论证及 (1) 可用**任意固定的** $u_*=U$。带荷的[共同四次式](moment-shift.md#结论)同样扩张。更具体地，有 $c_F,C_F>0$ 使
$$
        \log\phi(uF_L)+\tfrac12 u^2 V_L
                  \le C_F (u^2+u^4)/L\qquad (|u|\le c_F L).
                                                                    \tag{7}
$$
因为 (5) 的误差至多 $C_F u^4/L$，(6) 两项误差各线性于 $|u|$，在凸性比较中产生 $C_F u^2/L$。相应 $c_F$ 只须保证单步变化足够小。若 $\operatorname{curl}F\ne0$，把 $c_F$ 再取小可使 (7) 上界不超过 $u^2 V_L/4$。
