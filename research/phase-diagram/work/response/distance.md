# 有序分支上所有长键的实际场响应

研究推导，待复核。取[连通谱的迹](band.md)的模型和记号，特别 $A=(N-1)m^3/\rho^2$，$\lambda=m/\rho$，$J$ 为任一有序紧区间。写
$$
 F_h(x)=\mu_h(s_0\cdot s_x),\qquad
 D(x,h)=F_h(x)-F_0(x),\qquad r=|x|_2\ge1 .
$$
$F_0$ 可从任意零场平移不变态读取，见[零场分类](../../../ising-to-o-n/work/continuity/sphere.md)。则对所有 $x\ne0$ 和充分小的 $h\ge0$，有某个 $0<\eta<1$ 使
$$
 \boxed{\quad
 \partial_h F_h(x)=\frac{A}{8\pi}\frac{1-e^{-r\sqrt{\lambda h}}}{\sqrt{\lambda h}}
        +O_J\big(\min(r,h^{-1/2})^{1-\eta}\big).
 \quad}                                                             \tag{1}
$$
零场读右导数，主项为 $A r/(8\pi)$。故对充分长的**每一条**键、每个足够小的场，响应严格为正，长度下限与场无关。短键尚无这样的符号控制。特别由[磁化的温度导数 (8)](../thermal/velocity.md#磁化的温度导数)，最近邻给
$$
                    \partial_h F_{0+}(e_1)=m'(\beta)/3 .             \tag{2}
$$

积分给
$$
  D(x,h)=\frac{A}{4\pi\lambda}
     \left(\sqrt{\lambda h}-\frac{1-e^{-r\sqrt{\lambda h}}}r\right)
      +O_J\big(h\min(r,h^{-1/2})^{1-\eta}\big).                      \tag{3}
$$
尤其当 $h\downarrow0$，$r\to\infty$，$hr^2\to0$，
$$
                  D(x,h)\sim\frac{A}{8\pi}h r .                     \tag{4}
$$
在这一范围，若先分别展开均值平方和连通二点的差，两项 $\sqrt h$ 主项抵消。这里直接微分带零点的乘子，因此允许 $r$ 发散得任意慢。

## 推导

用单位长度及正场连通谱，
$$
                  1-F_h(x)=\int(1-\cos(k\cdot x))S_h(k)\,dk.
$$
在正场微分，代入[逐频估计 (1)](band.md)。主项的积分扩展至全空间只付有界常数。对 $q>0$，
$$
 \int_{\mathbb R^3}\frac{1-\cos(k\cdot x)}{(|k|^2+q^2)^2}
                   \frac{d^3 k}{(2\pi)^3}=\frac{1-e^{-qr}}{8\pi q}.
$$
可将分母的倒数写成 $\int_0^\infty t e^{-t(|k|^2+q^2)}dt$ 作高斯积分。误差用 $1-\cos(k\cdot x)\le C\min(1,r^2|k|^2)$，径向积分在 $r^{-1}$ 处分开得 $C r^{1-\eta}$，只用常数界并在 $\sqrt h$ 处分开得 $C h^{-(1-\eta)/2}$。固定 $x$ 时可积控制为 $C r^2 |k|^{-2}$。由原点外的谱导数极限，$\partial_h F_h(x)$ 在 $h\downarrow0$ 有极限，且 $F_h(x)$ 由紧性与分类趋于 $F_0(x)$。故 (1) 延长至零。对 $x=e_1$ 在正场有 $3\partial_h F_h(e_1)=\partial_\beta M$，取极限得 (2)。积分 (1) 并用 $\int_0^h t^{-(1-\eta)/2}dt=2h^{(1+\eta)/2}/(1+\eta)$ 得 (3)。

## 一个只涉及有限距离的后果

在固定 $J$ 上令 $g_\beta(x)=\partial_h F_{0+}(x)$，$g_\beta(0)=0$。它有带符号的表示
$$
 g_\beta(x)=\int(1-\cos(k\cdot x))\,L_\beta(k)\,dk,\qquad
 L_\beta(k)=-\partial_h S_{0+}(k).
$$
$L_\beta(k)$ 在原点附近为正，且在其余区域一致光滑。故存在有限的 $C_J$ 使 $g_\beta(x)+C_J\mathbf1_{x\ne0}$ 是条件负定函数。确实只须将 $L_\beta$ 加上常数使其非负，再对系数和为零的有限表展开平方。这没有使 $C_J$ 在趋向有序分支端点时保持有界。若能在有限右端附近取 $C_J\le C m$，则由 (2) 有 $m'\ge-3C m$，足以排除该右端。对每个内部紧区间成立的估计不能代替这条端点控制。
