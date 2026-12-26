# 直管内无散键系数的填充

**研究推导，待复核。** 在一份有限格步的直线段 $\Gamma$ 周围取管。以下 $D$ 为原格外差分，$D^*$ 为其计数伴随。管宽 $r\ge1$ 用格步计。取包含该管固定倍扩大的立方，或在足够大环面上限于这一位置。

## 一个横向原函数

设 $a$ 是实键表，$D^*a=0$，支在距 $\Gamma$ 不超过 $r$ 格步。则有面表 $b$，
$$
             D^*b=a,\qquad
      \|b\|_\infty\le C r\|a\|_\infty,\qquad
   \operatorname{supp} b\subseteq
                      \{x:d(x,\Gamma)\le C r\}.                    \tag{1}
$$
常数不依赖管长。证明可在无限格进行。令第一坐标 $i$ 为段的最大投影方向，横向为 $y,z$。段的轴心随 $i$ 变化时每步各横坐标改动至多一，在两个末端向外作常延拓。写 $\partial_1,\partial_y,\partial_z$ 表后向差分。记三个键分量为 $a_1,a_y,a_z$，则
$\partial_1 a_1+\partial_y a_y+\partial_z a_z=0$。每层 $\sum_{y,z}a_1(i,y,z)=0$，因为此量恒定而支撑有限。

取每层的 $y$ 方向概率密度 $\lambda_i$，支在轴心附近 $Cr$ 内，
$\|\lambda_i\|_\infty\le C/r,\ |\lambda_i-\lambda_{i-1}|\le C/r^2$。可用归一的平滑平移获得。写 $S_y,S_z$ 为分别沿该轴从负无穷累加至当前坐标的算子。置
$$
 \begin{aligned}
        u_i(z)&=\sum_y a_1(i,y,z),\\
        b_y&=S_y(a_1-\lambda_i u_i),\qquad
        b_z=\lambda_i S_z u_i .
 \end{aligned}
$$
则 $\partial_y b_y+\partial_z b_z=a_1$。二者都在所述扩大内，上确界均至多 $Cr\|a\|_\infty$。余下横向表 $w=(a_y+\partial_1 b_y,a_z+\partial_1 b_z)$ 在每层无散。特别有
$$
            \|w_z\|_\infty\le C\|a\|_\infty .
$$
确实 $\partial_1 u_i=-\partial_z\sum_y a_z$，故
$\lambda_i S_z\partial_1 u_i$ 有此界，$\partial_1\lambda_i$ 乘 $S_z u_{i-1}$ 同样有此界。由横向无散，$\sum_y w_z=0$，取 $b_0=S_y w_z$，得 $\partial_y b_0=w_z,\ -\partial_z b_0=w_y$，且有相同支撑和所需的 $Cr$ 上界。将 $b_y,b_z,b_0$ 按上述符号作为三个面分量即可。该证明不要求两个横向余项分别都小。

若 $a$ 的管外尾为 $O(g^J)$，辅助体积和格步直径至多 $g^{-C_0}$，则截断后先把散度缺额沿管内格路集中到同一站。缺额总和零，沿每条路的上界至多 $C g^{J-C_0}$，可预先在截断半径和 $J$ 中留出固定幂。由此 (1) 在允许 $O(g^{J-C})$ 的键系数误差时仍适用。固定高度的截断半径可取 $r=C(R+\ell^m)$，$R=1\vee(\rho/a_j)$，$C,m$ 固定。若 $\|a\|_\infty\le C\ell^C R^{-3}$，输出有 $C'\ell^{C'}R^{-2}$ 的上界。

## 多个相邻槽

若一份多线性核对一枚键指标单独无散，可先固定其余指标，用同一算法将该槽换成一枚面槽。若键指标局限在其余指标附近的球，只需用球径作 $r$，不必付出整个管宽。对系数已有到最远指标的指数尾时，亦可先用[坐标树填面](../gauge/transport.md#单位和条件均值)，每一行按根到其余指标的距离只付固定多项式，保留较小的指数率。此时只要在实际闭曲率上有恒等式即可。后续的纯键二次项可直接留作双无散的键核，避免用两次宽度估计。
