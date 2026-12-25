# 给定整条桥以后每根横轴所少的平方

**研究推导，待复核。** 采用[一根空轴的直线报告](depletion.md#报告的选择)和[同时给出已走路径](slot.md#连同报告一起给出)中的三维最近邻、周期磁化率端点 $\beta_*$、任意固定有限 $N\ge3$、W 与纯牛顿可积纪录。固定任意有限多对 $O$ 内非负紧支光滑磁窗。先开这一组指定桥 $\Gamma$，在余图抽真实自旋并给横轴 $Y$ 同一份报告 $\mathcal F$，保留整条格点路径。允许空桥表。用 $\mathbb Q_\Gamma$ 表这些资料的联合未归一测度。

## 条件均值

以 $\pi_0$ 表无桥后验作为报告的函数，$\pi_\Gamma$ 表余图后验作为路径和报告的函数。每个格点的实际自旋仍用单位球面的坐标规范，不带 $\sqrt2$。写 $T_i$ 为已开桥实际时间之和，$m_R=R^3 b_R$。给定共同报告，
$$
      Y_i=y_i+x_i e_i,\qquad Y_i^*=y_i+x_i^*e_i,\qquad
             X_i^2+x_i^2=(X_i^*)^2+(x_i^*)^2+T_i=1-|y_i|^2 .
$$
星号标记余图。已知全部 $Y_i$ 处仍取 $x_i=x_i^*=0$。$v\in C_c^\infty(O)$ 为实测试，$v_i=v(i/R)$。则对所有有限 $p\ge1$，在 $L^p(d\mathbb Q_\Gamma)$ 有
$$
 \boxed{\quad
 \begin{aligned}
  \frac1{m_R}\sum_i v_i
    \left[\pi_\Gamma(Y_i^*Y_i^{*\mathsf T})-\pi_0(Y_iY_i^{\mathsf T})
                          +\frac{T_i}N I_{N-1}\right]&\to0,\\
  \frac1{m_R}\sum_i v_i
    \left[\pi_\Gamma((x_i^*)^2)-\pi_0(x_i^2)+\frac{N-1}N T_i\right]&\to0,\\
  \frac1{m_R}\sum_i v_i
    \left[\pi_\Gamma((X_i^*)^2)-\pi_0(X_i^2)+\frac1N T_i\right]&\to0 .
 \end{aligned}
 \quad}                                                             \tag{1}
$$
因此给出与原图共用的报告后，一根剩余实参数所少的平方，在平滑尺度上是空轴所少平方的 $N-1$ 倍。终局资料及整条路径均可作有界筛选，不要求这份筛选对各桥分别作用。

## 给定资料以后的点分裂

用 $D_Y(v)$ 表[真平方矩阵](depletion.md#终局真平方的残差)，余图中用
$$
       D_Y^*(v)=\frac1{\alpha m_R}\sum_i v_i
            \left[Y_i^* Y_i^{*\mathsf T}
                   -\frac{1-T_i}N I_{N-1}\right],
                            \qquad\alpha=1/\sqrt2 .
$$
这里的定心随余图半径改变。令 $Q_{X,\ell}(v)$ 为按同页定义的平滑磁 Wick 平方的一半，$Q_{Y,\ell}(v)$ 为横色的平滑磁 Wick 乘积矩阵的一半，各份 Wick 定心始终用连续 $G$；余图用星号。用 $\simeq$ 表先送偶周期热力学、再送格距、最后 $\ell\downarrow0$ 时所有固定有限次的平均误差上极限为零。则
$$
  D_Y^*(v)\simeq Q_{Y,\ell}^*(v)-
       \frac{I_{N-1}}N\left[Q_{X,\ell}^*(v)+\operatorname{tr} Q_{Y,\ell}^*(v)\right].
                                                                    \tag{2}
$$
这是[余图中的二次投影](../reconnect/spare.md#余图中的二次投影)对平方差的结果再极化。也可直接对每枚两色平方差将所有已开桥改在第三色读，放开其配对，以原图的同一误差和磁高矩上控。这里先把报告积分掉即可。无桥式同样成立。

对固定 $\ell$，由[给定报告及整桥后的磁矩 (5)](slot.md#连同报告一起给出)，$\pi_\Gamma Q_{X,\ell}^*(v)\to0$。确实对每个平滑中心都可使用该式，中心积分的支配由共同正窗的高矩给出。横轴磁窗可直接用无桥报告重构。具体地，对给定 $k$ 条桥和非负的余图横轴与报告读数 $H$，用一份共同的非负磁窗 $f$ 盖住全部端窗，有
$$
       \int\pi_\Gamma H(Y^*,\mathcal F)\,d\mathbb Q_\Gamma
          \le C_k\,\mathbb E_{\mathbf1}
                      [H(Y,\mathcal F)\,X(f)^{2k}] .                 \tag{3}
$$
这是在给定横色后的 Ising 图上放开配对，报告只用横色。磁窗 $X(f)$ 按通常定标。用 $H$ 为无桥横色重构误差的任意固定次绝对幂，由[横轴磁窗 (3)](depletion.md#报告的选择)及 Cauchy，左端趋零。固定平滑半径时乘积亦可，故 $\pi_\Gamma Q_{Y,\ell}^*(v)-\pi_0 Q_{Y,\ell}(v)\to0$。对无桥报告的函数，(3) 同样把各固定阶的平均趋零传到 $d\mathbb Q_\Gamma$。

在 (2) 和无桥式分别条件化并相减，就有
$\pi_\Gamma D_Y^*(v)-\pi_0D_Y(v)\to0$，这正是 (1) 第一行。取迹给第二行，用半径恒等式得第三行。又有
$$
       D_Y^*(v)-\pi_0 D_Y(v)
                     \simeq-\frac1N I_{N-1} Q_{X,\ell}^*(v).
                                                                    \tag{4}
$$
因此在实际余图自旋上不取条件均值时，(1) 第一行的左侧相应多出一份 $-\alpha I_{N-1}Q_{X,\ell}^*(v)/N$；该项在给定报告和路径后的各固定阶条件矩仍趋于原高斯 Wick 平方矩，按先格距后去平滑的次序。这里用 (5) 对有限个平滑中心的乘积，积分由同一共同正窗支配，最后用 $G^2$ 局部可积及高斯固定阶矩界。

## 任意小体积内的两份真样本

在上述联合测度上，给定路径与报告后，另抽一份 $\pi_0$ 样本，与 $\pi_\Gamma$ 的真样本条件独立。对固定紧集 $K\subset O$，可依路径选择平滑函数 $0\le w\le1$，只从一份足够缓慢增大的有限表选择，满足以下性质。

* $\operatorname{supp}w\subset O$，支撑体积趋零。除去质量趋零的事件，$w$ 在全部属于 $K$ 的桥访问点为一。
* 对固定实 $v\in C_c^\infty(O)$，$\operatorname{supp}v\subset K$，有
  $$
    \frac1{m_R}\sum_i v_i w(i/R)
      \big[Y_i^*Y_i^{*\mathsf T}-Y_iY_i^{\mathsf T}\big]
        +\frac{I_{N-1}}{N m_R}\sum_i v_i T_i\longrightarrow0
                                      \quad\text{于二阶均方}.        \tag{5}
  $$
  相应的两根真坐标平方差用 (1) 的系数也成立。

先固定 $\epsilon>0$。有限条参考桥的轨迹并集在 $K$ 内有零 Lebesgue 体积，因三维布朗运动对每个固定非起点的点命中概率为零，起点也有密度。可用有理小盒的有限并覆盖此交集，闭包在 $O$ 内，体积小于 $\epsilon$。开覆盖条件在一致曲线空间中为开事件，因常延拓的有限时长曲线像为紧集，只需它与 $K$ 中未覆盖部分不交。取可数表的有限前缀，使未被任一方案覆盖的参考质量小于 $\epsilon$。可将小盒稍扩大，给每个方案取体积小于 $2\epsilon$ 的支撑及在原盒并上恒一的光滑 $w$。由[联合轨迹极限](../saturation/zero.md#牛顿平台)，真实轨迹除去上极限质量至多 $\epsilon$ 的例外能用其中一项，取第一个适用的 $w$，失败时取零。

对有限表中每个 $w$，分别用 (4) 及其无桥式。对 $vw$ 测试，两份条件残差的二阶矩在 $L^1(d\mathbb Q_\Gamma)$ 中趋于常数，至多为
$$
      C_{N,v}\iint_{\operatorname{supp} w\times\operatorname{supp} w}
                            G(x,y)^2\,dx\,dy\le C_{N,v,O}\epsilon .
$$
确实 $G^2$ 在有界盒上沿一端积分一致有界。给定路径选 $w$ 后，误差仍趋零，因表有限；常数部分只取最大值，不乘表长。相减时共同的 $\pi_0 D_Y(vw)$ 消去，故 (5) 的二阶均方误差平方上极限为 $O(\epsilon)$，加上覆盖失败的费用。后者由实际紧区时间四阶矩和 Cauchy 为 $O(\sqrt\epsilon)$。最后选 $\epsilon\downarrow0$ 的对角列。取迹并用半径式得到另外两项。

(5) 限制了在桥附近两份真样本的差，仍不表示只在真实格点访问集上取和也有相同结论。格点方向 $e_i$ 的变化可能在平滑邻域内相互平均。
