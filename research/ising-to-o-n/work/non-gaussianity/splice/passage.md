# 真实首穿附近超过对数的一段

**研究推导，待复核。** 在[固定倍数对数距离](route.md)中使用[内盒的可见熵](entropy.md)。令 $\kappa$ 是[整盒耦合 (1)](../../uniform-phase-diagram/center/hamming.md#结论)中的指数。对每个 $0<\sigma<\kappa/3$ 和 $\epsilon>0$，使用[真实首穿旋转](adjacent.md#结论)的设置及 $K=\log(2+R)$，有
$$
 \boxed{\quad
 \int_0^{v_0}\!\!\int
    \sum_{\substack{p\in I\\ d(j,p)\le K^{1+\sigma}}}
       |Y_{L,p}^\chi|\big(|G_j|+|E_j|+|L_{pj}|\big)\,d\lambda\,dv
                 \lesssim_{\sigma,\epsilon,t,A} R^{-1/2+\epsilon}.
          \quad}                                                    \tag{1}
$$
距离为同层格距，$I$ 预定，至多含 $R^A$ 个位置。$R$ 仍沿宽二荷纪录取极限。无需 W，在 W 下才把整体旋转认作真实首段测试的普通桥质量。$\kappa$ 很小，(1) 尚不含 $R$ 的固定正幂距离。

## 有向核的接段

取
$$
      \sigma<\theta<\kappa/3,\quad
           \tfrac12<\gamma<1,\quad 3\theta<\gamma\kappa,\qquad
               b=\lfloor K^\theta\rfloor,\quad l=\lfloor K^\gamma\rfloor .
$$
此处 $\gamma$ 取充分接近一。任意整数步长 $b\ge1$ 都有 $G(b e_1)\gtrsim b^{-2}$。否则[盒面收缩判据 (5)](../../continuity/cut.md#切面)适用于某个盒子，因为每个面上的二点由法向反射 Cauchy 界为相应轴值。这与端点处不可和矛盾。

给定两个首层点 $i,j$，$d(i,j)\le K^{1+\sigma}$。按[内部接段](route.md#右半图上的短距离比值)把两端先投影到距首层 $l$ 格处，中间按轴向 $b$ 格步，余量留给接路。统一平移取遍边长 $l$ 的立方体。对每个格步，取容纳其全部平移起终点的边长 $2l$ 的内盒，盒子仍避开所有磁腿。由[内盒误差 (1)](entropy.md#结论)，除了比例至多
$$
                        \delta=C b^2 l^{-\kappa}
$$
的平移，该步核至少为 $c b^{-2}$。所失记录权至多 $C e^{-c l^2}$。对该盒所有角边副本条件期望的总和，以[正指数矩 (4)](route.md#右半图上的短距离比值)截到 $C l^3$，所失记录权为体积上指数小。坏平移用[直接添路式 (2)](route.md#平衡背景下的接段)，同一格边至多用 $b$ 次，所以每个格步在所有平移中的平均负对数至多
$$
                  C\log(2+b)+C\delta b\log(2+1/\delta)
                           \ \lesssim\ \log K .
$$
末步用 $3\theta<\gamma\kappa$。

接路按同文的截断，除去 $O(R^{-M})$ 的质量后，每条接路负对数至多 $C_M l\log K$，$M$ 可任意预定。所有接路和平移格步的总数只有 $K$ 的固定次幂。因为 $2\gamma>1$，盒上例外总和仍小于任意负幂。用[平衡背景的接段 (1)](route.md#平衡背景下的接段)并对平移取平均，得到
$$
              -\log A_{q,a}(i,j)
                \lesssim_M \big(K^{1+\sigma-\theta}+l\big)\log K
                         =o(K)
$$
于上述例外外。

## 两列计数的权重

[转回有首穿的记录](route.md#返回首穿记录)只用一次密度的二阶矩和一次对辅助腿对数 $a$ 的平均，因此仍有 $H_R(Q_i)/H_R(Q_j)\ge R^{-\eta}$，$\eta>0$ 任意，例外可取任意负幂。这里 $Q_i=n+\mathbf1_{i+}$，正权是 $H_L(n)(C_{j+}^* H_R)(n)$。将这一比较用于[逐段添对能量](walk.md#逐段使用添对能量)，位移数及路段数仍为 $K$ 的固定次幂，取 $\eta<\epsilon$ 即得 (1)。
