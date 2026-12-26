# 固定中心异常迫使真实半径上的低角谱

**研究推导，待复核。** 取[有限延伸的四图](radial.md#有限延伸和齐次场)的尺寸和异常假设，固定 $N\ge5$，$m_*(\beta)=0$。以下两端和内场全沿同一轴 $T$，可以在**任意给定数目** $2\le k\le N$ 的角分量上读异常。特别允许只用 $T,Y$ 两根轴的实际条件圆周。

## 场和半径

取[低维实场的内块估计](shell.md)的 $\alpha,\theta$ 和
$$
      w=n^{-2+2\theta}\log^{-2\theta}(2n),\qquad
      h_i=w+L_i+R_i,\quad L=t\mathbf1_{\rm 左端},\quad
      R=s\mathbf1_{\rm 右端}.
$$
外加作用为 $\sum_i h_i T_i$，延伸层也加 $w$。由该文[整柱求和](shell.md#整柱求和)和[四图选样](radial.md#有限延伸和齐次场)，可选一张有限柱和两原端强度，使
$$
     \Gamma=L^{\mathsf T}KR\ge cD/\log(2n),\qquad
     |\Lambda|^{-1}\sum_i\mathbb E T_i\le C(\log(2n)/n)^{2\theta}.
                                                                  \tag{1}
$$
这里 $K_{ij}=\mathbb E Y_iY_j$。所有场同向时同样的交比积分只须一根未用的横向坐标作角速度。记 $\Lambda$ 为所选柱，$A$ 为截面积，$D=A/n$。

在含 $T,Y$ 的固定 $k$ 维块读出半径表 $r$，条件角为单位向量 $\omega_i\in S^{k-1}$，$T_i=r_i\omega_i^T,\ Y_i=r_i\omega_i^Y$。几乎处处 $r_i>0$，条件角的作用为
$$
          \beta\sum_{\{i,j\}} r_i r_j\omega_i\cdot\omega_j
                   +\sum_i h_i r_i\omega_i^T .
$$
用 $\langle\cdot\rangle_r$ 记期望，$K^r_{ij}=\langle Y_iY_j\rangle_r$，$m_i^r=\langle T_i\rangle_r$，$\Gamma_r=L^{\mathsf T}K^rR$。二点核及磁化都乘回了半径。角向奇函数的 Poincaré 常数定义为
$$
  C_{\rm odd}(r)=
    \sup_F\frac{\langle F^2\rangle_r}{
              \sum_i r_i^{-2}\langle|\nabla_{\omega_i}F|^2\rangle_r},
$$
取非零光滑实函数，要求所有 $Y$ 同时反号时 $F$ 变号。

## 结论

在所选实际半径律下，概率至少为 $c/\log(2n)$ 同时有
$$
 \boxed{\begin{aligned}
       &\Gamma_r\ge cD/\log(2n),\qquad
              C_{\rm odd}(r)\ge c n^2/\log^2(2n),\\
       &|\Lambda|^{-1}\sum_i m_i^r
                 \le C(\log(2n)/n)^{2\theta}\log(2n),\\
       &0\le K^r_{ij},\qquad
                \sum_j K^r_{ij}\le m_i^r/w\le r_i/w\quad(i\in\Lambda).
 \end{aligned}}                                                      \tag{2}
$$
其中行和界对每张表都成立。故在这些圆周图上，只要证明 $C_{\rm odd}(r)\le C w^{-\sigma}$ 对某个 $\sigma<1+\alpha$ 成立，就能排除固定中心异常。也可允许估计仅在例外概率 $o(1/\log n)$ 之外成立。这里利用 $2-2\theta=2/(1+\alpha)$。谱隙的这个反向估计仍未证明。

## 固定表的证明

给定各点除 $Y$ 外的其它坐标后，符号为无场铁磁 Ising，故 $K^r_{ij}\ge0$。共同转动给 $m^r=K^r h$，因此有行和上界。取格点系数 $f$，对 $T,Y$ 平面以速度 $f$ 作转动，在每点取 $D_fT_i=-f_iY_i$。记 $J_f$ 为边作用的一阶导数。把各处外场改为相应的局部转角，再用变量代换将转角移到边上，二阶导数给
$$
 \langle J_f^2\rangle_r+
     \tfrac12\sum_{ij} h_i h_j K^r_{ij}(f_i-f_j)^2
       =\beta\sum_{\{i,j\}}(f_i-f_j)^2
                         \langle T_iT_j+Y_iY_j\rangle_r .
                                                                  \tag{3}
$$
这里只须对场项直接微分，再用 $m^r=K^rh$ 合并。$J_f$ 的均值为零。$f$ 在原左端为一、右端为零、层间线性并向外保持常值时，(3) 给 $\Gamma_r\le CD$。$\mathbb E\Gamma_r=\Gamma$ 及 (1) 给第一项的概率下界；第二行由 Markov 不等式并用 (1) 的磁化界，在这一批表内只需再去掉一半概率。

剩下的谱估计不需选择半径律。令 $f$ 在左端及其延伸为一，在 $n/4$ 层之前线性降到零，之后为零。$g$ 是从右端起的对应截断。置
$$
             F_L=\sum_i f_i h_i Y_i,\qquad
             F_R=\sum_i g_i h_i Y_i .
$$
这里须包括两段中的小场 $w$。由 $K^r\ge0$ 逐项有 $\langle F_LF_R\rangle_r\ge\Gamma_r$。按[层间布朗桥](../../../ising-to-o-n/work/center-kernel/heat.md#一连续切口)，在各竖边两端的实际向量 $r_i\omega_i$ 间插入扩散系数 $1/\beta$ 的桥。各层模长虽不同，但在给定 $r$ 后都是常数，热核可差一个只依赖 $r$ 的因子。取[实柱平均](radial.md#两个只用可见方向的信号)中的中间时间集合 $I$。记
$$
         Q_\tau(z)=\langle F_R\mid S_\tau=z\rangle_r,\qquad
         V_r=\frac1{|I|}\int_I
               \mathbb E[Q_\tau(S_\tau)\mid(r_i\omega_i)_{i\in\Lambda}]\,d\tau .
$$
在左段按 $f$ 分部，因桥切面不动，$\langle J_f\mid S_\tau\rangle_r=\langle F_L\mid S_\tau\rangle_r$。右段同理，故 (3) 给 $\langle Q_\tau^2\rangle_r\le CD$。左右条件独立给 $\langle J_f V_r\rangle_r=\langle F_LF_R\rangle_r$，从而 $\langle V_r^2\rangle_r\ge c\Gamma_r^2/D$。桥的反射对称性表明 $V_r$ 是所需的奇函数。

[右预测耗散](../../../ising-to-o-n/work/center-kernel/heat.md#三横向预测的总预算)及每个点只在两步内出现，给
$$
     \sum_i r_i^{-2}\langle|\nabla_{\omega_i}V_r|^2\rangle_r
         \le \frac C{|I|^2}\int_I
                           \langle|\nabla Q_\tau|^2\rangle_r\,d\tau
         \le CD/n^2 .
$$
这是因为对 $\omega_i$ 求导时，桥均值的导数多出 $r_i$。于是任一表上有 $C_{\rm odd}(r)\ge c n^2(\Gamma_r/D)^2$，得到 (2)。

## 有界奇函数也足够

(2) 迫使出现的函数可以取为绝对值至多一。更具体地，在同一批表上有一个光滑奇函数 $B_r$，满足
$$
  \boxed{\qquad
      |B_r|\le1,\quad
      \langle B_r^2\rangle_r\ge\frac{c}{\log^2(2n)\,\ell_n},\quad
      \sum_i r_i^{-2}\langle|\nabla_{\omega_i}B_r|^2\rangle_r
                    \le\frac{C}{n^2\ell_n},
       \qquad\ell_n=\log\log(10n).
         \qquad}                                                    \tag{4}
$$

确实，改变每条边的 $T,Y$ 相对转角为 $x(g_i-g_j)$ 时，配分不超过原值。这可先固定平面外坐标，再把角作用与非负实场作 Fourier 展开，新增相位的模都是一。指数关于 $x$ 的二阶导数模不超过 $C D$，故对任意实 $x$ 有 $\langle e^{xJ_g}\rangle_r\le e^{CDx^2}$。由 $Q_\tau$ 的条件期望公式和 Jensen，两次取平均后仍有 $\langle e^{x V_r}\rangle_r\le e^{CDx^2}$。于是
$$
      \langle V_r^2\mathbf1_{\{|V_r|>K\sqrt{D\ell_n}\}}\rangle_r
                      \le CD(1+K^2\ell_n)e^{-c K^2\ell_n}.
$$
取固定 $K$ 充分大，此量为 $o(D/\log^2(2n))$。将 $V_r/(2K\sqrt{D\ell_n})$ 复合一个绝对值至多一、在 $[-1/2,1/2]$ 上为恒等、导数绝对值至多一的光滑奇函数即可。

因而只要求对绝对值至多一的光滑奇函数有
$$
      \langle B^2\rangle_r
        \le C w^{-\sigma}
             \sum_i r_i^{-2}\langle|\nabla_{\omega_i} B|^2\rangle_r
                     +o\left(\frac{1}{\log^2(2n)\,\ell_n}\right),
                  \qquad \sigma<1+\alpha,
$$
仍足以排除异常。只支在极小概率构形上的慢模本身不能产生 (4)。
