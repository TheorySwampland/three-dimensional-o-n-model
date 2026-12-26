# Wick 列上小圈时间平方和在均值下消失

**条件定理，研究推导待复核。** 取三维最近邻 XY 的 $\beta_\chi$ 零场自由态。用[小圈与交叠](light.md)的 $D_R=R D\cap\mathbb Z^3$，$D$ 为固定立方盒，$X_R$ 为全格点积盒和，$a_R=X_R/R^3$。考察一列按此单位磁场极限联合高斯、二点格胞核局部强 $L^2$ 收敛的尺度。只要求极限单色核 $c$ 满足
$$
       \lim_{r\downarrow0} r^{-3}\int_{|x|\le r} c(x)^2\,dx=\infty .
                                                                    \tag{1}
$$
在这里的全格归一化下，(1) 已由[滑动红外](../../infrared/scale.md)给出。确实 $X_{\lfloor rR\rfloor}/X_R\gtrsim r^2$，局部强收敛并用 Cauchy 即得。允许在每个尺度先以足够大有限自由盒逼近。

在两份真空的[单层重配](../current/background.md#只删一个角层)中，记 $l_\Gamma=X_R^{-1}\sum_{i\in D_R} T_i(\Gamma)$ 为一条 $\alpha$ 圈在盒中用掉的时间，$l_i^0$ 为该点余份除以 $X_R$。则
$$
      \boxed{\quad \lim_{\delta\downarrow0}\limsup_R
            \mathbb E\left[\sum_{\Gamma:l_\Gamma\le\delta}l_\Gamma^2
                       +\frac12\sum_{i\in D_R}(l_i^0)^2\right]=0 .
                      \quad}                                      \tag{2}
$$
同样可用另一层。这个加强不只给出[正概率事件](light.md)，但它用到了没有平方接触。下文没有假设两层的无条件配对独立。

## 另一层恢复正平方

取两份独立原自旋，两个实坐标记作 $X,Y$ 及 $X',Y'$。两枚原格交叠为
$$
     W_R^\alpha(h)=X_R^{-1}\sum_i h(i/R)(X_i X'_i-Y_iY'_i),
      \quad W_R^\gamma(h)=X_R^{-1}\sum_i h(i/R)(X_i X'_i+Y_iY'_i).
$$
由[两套实色时间](component.md#共同重图)，给定共同无向重数，两层分别独立配对、赋时及分色。它们的有号时间之和正好给这两张表的联合律。特别，在进一步给定两层的无色圈与时间以后，$\alpha$ 层每枚圈的符号独立公平，余份用反正弦变量；它们也独立于另一层的全部符号和余份分色。

仍以 $X,Y,X',Y'$ 表示极限中的四份独立实高斯场，协方差均为 $c$。由强 $L^2$ 收敛，在固定盒及光滑测试上的两枚交叠联合趋于
$$
                  W^\alpha=XX'-YY',\qquad W^\gamma=XX'+YY' .
$$
这是[交叠矩](../recurrent/bubble.md#没有外腿的重叠矩)的无接触情形。也可先将每个因子光滑化，用两副本独立和二点强收敛消去二阶误差。

只给出 $W^\gamma$ 的光滑读数，即可恢复
$$
                    S={:X^2:}+{:X'^2:}+{:Y^2:}+{:Y'^2:}.
$$
确实对 $W^\gamma(x)W^\gamma(x+v)$ 用[局部重叠恢复](square.md#核的选取)的同一核和两倍的确定中心化。来自 $XX'$ 与自身、$YY'$ 与自身的两个读数各自按该文 (2) 收敛。交叉项在二阶均方下消失，因为两套场互相独立，其误差平方正由[四阶部分 (5)](square.md#只保留一次收缩)上界。对指示函数 $\mathbf1_D$ 通过有界光滑逼近，局部 $c^2$ 可积保证二阶收敛。故 $S(D)$ 是 $W^\gamma$ 的可数多个固定测试的可测函数。

尤其 $Q=S(D)+2 W^\alpha(D)$ 是 $(X+X')$ 与 $(Y-Y')$ 在 $D$ 的 Wick 平方之和。记 $\lambda_j$ 为 $c$ 限于 $D$ 的协方差算子非零特征值，则 $\lambda_j>0$，$\sum_j\lambda_j^2<\infty$。故
$$
           \log E e^{-tQ}
                =\sum_j\big[4t\lambda_j-\log(1+4t\lambda_j)\big]
                =o(t^2)\qquad(t\to+\infty).                       \tag{3}
$$
只须按独立高斯坐标作有限截断。每个固定 $t>0$ 的二倍剂量也有有界指数矩，故可取极限。除以 $t^2$ 后的级数逐项趋零，且由常数乘 $\sum\lambda_j^2$ 支配。

## 一枚条件高斯变量不能留下

沿任意 $\delta_R\downarrow0$，把 $W_R^\alpha(D)$ 分成 $U_R+V_R$，其中 $V_R$ 收下 $l_\Gamma\le\delta_R$ 的所有圈及全部余份。只保留这部分的符号和余份分色未读，其余资料均可先给出。条件方差为
$$
                 H_R=\sum_{l_\Gamma\le\delta_R}l_\Gamma^2
                                 +\frac12\sum_i(l_i^0)^2 .
$$
余份的和在 $D_R$ 上取。$H_R$ 在二阶均值下有界，因为条件二阶矩 $\mathbb E[(W_R^\alpha(D))^2\mid\text{所给资料}]=U_R^2+H_R$，而 $W_R^\alpha(D)$ 有一致四阶矩。后者直接由[交叠矩](../recurrent/bubble.md#没有外腿的重叠矩)或两套 Wick 上界得到。

取子列令 $U_R,H_R,V_R$ 和恢复 $S(D)$ 所用的另一层读数共同收敛，各极限记为不带 $R$ 的量。给定 $U,H$ 与这些读数，$V$ 的条件律恰为 $N(0,H)$。具体地，每个固定实频率 $u$ 的条件特征函数是[小圈特征函数 (3)](light.md#交叠的特征函数)中相应因子的乘积。其对数与 $-u^2 H_R/2$ 的差为 $O_u((\delta_R^2+X_R^{-2})H_R)$。乘上其余收敛读数的任意有界连续柱函数后传极限，给出该条件律。

于是
$$
            E e^{-tQ}=E\exp[-t(S(D)+2U)+2t^2H] .
$$
若 $H>0$ 有正概率，可取 $h>0$ 与 $B<\infty$，使 $H\ge h$ 且 $|S(D)+2U|\le B$ 有正概率。这与 (3) 矛盾。因此每个聚点都有 $H=0$，由一致可积性及对角选列得 (2)。

## 对交叉时间的含义

例如两片 $A_R,B_R\subset D_R$，权皆在零与一之间，记 $l_\Gamma(A_R)$ 等为相应时间。小圈的两片时间乘积之和在均值下消失，不要求两片分离。进一步，
$$
       \lim_{s\to\infty}\limsup_R
             E\sum_\Gamma l_\Gamma(A_R) l_\Gamma(B_R)
                                e^{-s l_\Gamma(B_R)}=0 .
$$
事实上在 $l_\Gamma>\delta$ 上可按 $y e^{-sy}\le1/(es)$ 和 $l_\Gamma\le l_\Gamma^2/\delta$ 求和，余下用 (2)。先送 $s\to\infty$ 再送 $\delta\downarrow0$。这消去了固定剂量极限里的微小交叉时间余项，尚未控制对任一正时间都计一次的几何触及。
