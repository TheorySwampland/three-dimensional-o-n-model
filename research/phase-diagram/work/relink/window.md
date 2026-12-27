# 任意非负窗的横向标准差与退序的容量判据

研究推导，待复核。三维最近邻，固定 $N\ge3$，逆温度在任意给定正紧区间。$\mu_{\beta,h}$ 为纵向 $X$ 的齐次场态，零场从正侧撤下，$Y,W$ 是两根横轴。对非负有限支撑概率表 $f$，写
$$
             Y_f=\sum_i f_i Y_i,\quad
             K_{\beta,h}(f,f)=\mu_{\beta,h}Y_f^2,\quad
             m_\beta=\mu_{\beta,0} X_0 .
$$

## 标准差的温度模

对任意 $0<\tau<3/52$，
$$
  \boxed{\quad
     \sup_f \left|\sqrt{K_{\beta,0}(f,f)}
                          -\sqrt{K_{b,0}(f,f)}\right|
             \le C_\tau |\beta-b|^\tau .
     \quad}                                                         \tag{1}
$$
当 $m_b=0$，幂次可取任意 $0<\tau<7/104$。若另知 $M_b(h)=\mu_{b,h}X_0\lesssim h^s$，按[等磁化曲线 (2)](level.md#结论)可改取 $\tau<3s/(2+6s)$。常数不读窗直径、点数和各权重。

这与[三、四分量的两点式](orthogonal.md#两个远点的温度模)用途不同。后者控制一个任意位移的核本身。这里包括一般 $N$，在观测方差小时保留了开方前的尺度。对比[邻温传递](../fieldpower/reach.md)，这里包括 $\beta$ 已有序而场撤至零的情形，且在温度比较时可到比温差小的场强。

## 一条有限图的匹配估计

在有限平移不变环面上，场 $h>0$，写 $M=\langle X_i\rangle$，$K$ 是任一横轴的核。记
$$
      b(z)=\sum_x f(x) f(x+z),\qquad
            D=K(f,f)=K(\delta_0,b).
$$
$b$ 是概率表，$K(b,b)\le D$，后一点因为 $Y_b$ 是各个 $Y_f$ 平移的凸组合。给 $f$ 或 $b$ 加中心下标表示把整表平移。则
$$
  \boxed{\quad
       \left\langle X_i Y_{b_i}^2\right\rangle\le16 M D,\qquad
       \frac1V \operatorname{Var}\left(\sum_i Y_{f_i}^2\right)
                      \le 64\,\frac Mh K(f,f).
        \quad}                                                      \tag{2}
$$
这里 $V$ 是点数，底图可取任意有限交换群上平移不变的铁磁普通耦合。

先取 $i=0$。以 $\mathbf h$ 表共同场表，$W$ 与 $Y$ 各取一个实际横轴。由[实场二次型 (4)](../anisotropy/virtual.md#结论)的无记录情形，对非负表 $r,t$，
$$
     \left\langle W_r W_t Y_r Y_t\right\rangle
                                    \le K(r,t)^2 .
$$
该读数关于两表所有系数非负，由实配对直接看出。另有
$$
       \langle X_0 Y_b^2\rangle=\langle W_0 W_{\mathbf h}Y_b^2\rangle .
$$
可沿 $X,W$ 平面共同转动分部，或把 $X_0$ 的唯一一条通场腿改色。于是取 $r=\delta_0+b,\ t=\mathbf h+(M/D)b$，左侧保留一项就至少为 $(M/D)\langle X_0 Y_b^2\rangle$，右侧因 $K\mathbf h=M\mathbf1$ 至多 $16 M^2$。这说明首式。这里借助平移卷积使 $K(\delta_0,b)$ 恰好等于所求的观测方差，未把 $K(b,b)$ 换为常数。

再取 $F=\sum_i Y_{f_i}^2$，对 $Y_i$ 的偏导是 $2Y_{b_i}$。用[隐去一个平面的 Poincaré 界 (1)](../../../ising-to-o-n/work/center-kernel/projection.md#一模型和结论)，记录 $Y$，隐去 $X,W$，右端每个条件均值可在平均后还原为 $X_i$。得到
$$
                \operatorname{Var}F
                      \le \frac4h\sum_i\langle X_iY_{b_i}^2\rangle .
$$
代入首式即证 (2)。

## 从有限图到温度方向

记 $\mathcal S$ 为温度和场的任意一条可微曲线上的未中心化总得分，即自旋指数沿曲线的导数。平移平均和 (2) 给
$$
         \left|\frac d{dt}\sqrt{K(f,f)}\right|
                \le 4\sqrt{\frac Mh\cdot
                                \frac{\operatorname{Var}\mathcal S}V}.
                                                                    \tag{3}
$$
固定温度以 $t=h$ 为参数时，最后一因子是 $\partial_h M$。沿[等磁化曲线](level.md#只在磁化过小的区段提高场强)以逆温为参数时，它至多为 $p_{\beta\beta}$。因此 (3) 可直接替换该页由 (3) 得到的两种导数估计，不再有次数或点数常数。具体地，撤场的代价在 $h$ 处至多 $C h^{1/23}$，若 $M(h)\le u$ 也至多 $C u\sqrt{\log(2/u)}$。在 $\delta=|\beta-b|$ 的段上，场强不低于 $t$，磁化不低于 $u=(\delta t^{-2/3}\sqrt{\log(2/t)})^{1/2}$，沿曲线积分代价至多 $C u$。先固定窗再取体积，全部常数与窗无关。取 $t=\delta^{69/52}$ 得一般情形。当 $M_b(h)\lesssim h^s$ 时取 $t=\delta^{3/(2+6s)}$，两端的撤场起点磁化都为 $O(u)$，见[磁化平方 (1)](../pressure/quarter.md#真实磁化)，即得 (1)。

## 任意形状的容量

若 $b$ 为零磁化点，对含于一个半径 $r\ge1$ 立方体的非空有限集 $E$，置
$$
     \operatorname{Cap}_b(E)=
     \left(\min_{\substack{f\ge0,\ \sum f_i=1\\
                           \operatorname{supp} f\subset E}}
                                K_{b,0}(f,f)\right)^{-1}.
$$
正数性由 $K$ 逐项非负且有严格正对角项。对所有有序 $\beta$，有
$$
  \boxed{\quad
     D_\beta^{-1}+m_\beta^2/\rho_\beta
            \le C_\tau r\left(\operatorname{Cap}_b(E)^{-1}
                                        +|\beta-b|^{2\tau}\right)
                       \qquad(0<\tau<7/104).
        \quad}                                                      \tag{4}
$$
$D_\beta$ 是[每格步扩散常数](speed.md)。把 $E$ 平移至以零为中心。由[反射预测 (1)](../../../ising-to-o-n/work/continuity/prediction.md#结论)作用于有序纯态的 $Y_f$，近端反射距离取 $r+1$，其反射平方范数由 $K_{\beta,0}(f,f)$ 支付。远端送到无穷时，[横核主项](../rigidity/harmonic.md)逐点给出反射平方范数乘远端距离趋于 $m_\beta^2/(8\pi\rho_\beta)$，因两个窗各自质量为一。故 $m_\beta^2/\rho_\beta\lesssim r K_{\beta,0}(f,f)$。用 (1) 后在 $f$ 上取小，结合[访问密度比较 (1)](speed.md#任意尺度的上界)即得。

例如 $E=Q_r$ 取均匀表，右端至多
$$
        C_\tau\left(r^{-2}\sum_{Q_{2r}} K_{b,0}(0,x)
                                      +r |\beta-b|^{2\tau}\right).
$$
因此只需任意一份有限盒的观测数据，就可对邻近有序点的扩散逆常数作上界。若该点有 $\sum_{Q_{2r}} K_{b,0}(0,x)\lesssim_b r^{2-\epsilon}$，取 $r\asymp|\beta-b|^{-2\tau/(1+\epsilon)}$，便在相应的 $N$ 得到[严格衰减时的同一幂次](orthogonal.md#两个远点的温度模)。对全部 $N\ge3$ 可用[零磁化集合上的红外消失](../../../ising-to-o-n/work/non-gaussianity/summable/uniform.md)的实际盒和，不假设其消失速率。这些估计没有给出有序分支的方向。
