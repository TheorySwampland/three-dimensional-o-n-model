# 二荷幂降给出严格等温线和亚临界磁化率下界

**研究推导，待复核。** 取三维最近邻铁磁 XY 的自由磁化率端点 $\beta_\chi$。采用[正场二荷响应的严格幂降](source.md#结论)。沿用[横向核的逐步削弱](../../lee/transverse.md)，在每一步保留完整的同号二荷。以下不要求全格距极限或有序阈值的认定。

## 结论

令 $M(h)$ 为临界齐次纵场 $h$ 的全格磁化，$\chi_0(b)$ 为逆温度 $b<\beta_\chi$ 的全格零场单分量磁化率。存在 $\eta,\kappa>0$，使
$$
 \boxed{\qquad
      M(h)\ge c h^{1/(3+\eta)},\qquad
      \chi_0(\beta_\chi-t)\ge c t^{-1-\kappa}
       \qquad(0<h,t\ll1).
 \qquad}                                                            \tag{1}
$$
因此若相应幂指数存在，则等温线指数 $\delta\ge3+\eta$，磁化率指数 $\gamma\ge1+\kappa$。不需要先假设这两个指数存在。以下 $\eta$ 取二荷响应的指数，允许缩小到小于一。

## 在逐步削弱中保留同号项

有限自由图，$0\le h_i\le1$，总邻强有界。写 $C(i,j)$ 为零场单分量核，$K(i,j)$ 为正场横向核，$m_i=\langle X_i\rangle_h$，$H_{ij}=\langle\cos(\theta_i+\theta_j)\rangle_h$。则逐项有
$$
 0\le C-K\le c_*^{-1} K\operatorname{diag}(b) C,\qquad
         b_i=h_i m_i+\sum_{j\sim i} J_{ij} H_{ij} ,\qquad
         c_*=\tfrac12\exp(-1-\max_i\sum_j J_{ij}).                    \tag{2}
$$
与[原逐步估计 (1)](../../lee/transverse.md#有限图证明)只差 $b_i$。为见其在任意历史后成立，令振幅 $p_i\in[0,1]$ 进入耦合 $p_i p_jJ_{ij}$ 及纵场 $p_i h_i$，此处自旋读数仍是单位圆。对应的增压为 $P(p)=\log Z_p(h)-\log Z_p(0)$。有
$$
  \langle s_i\cdot s_j\rangle_{p,h}
       -\langle s_i\cdot s_j\rangle_{p,0}
      =2[K_p(i,j)-C_p(i,j)]+H_{ij,p}\le H_{ij,p}\le H_{ij}.
$$
用到了横向核随正场下降，以及把所有场接到共同幽灵点后同号二荷矩的 Ginibre 单调性。故
$$
             0\le\partial_{p_i}P(p)
               \le h_i m_i+\sum_j p_j J_{ij} H_{ij}\le b_i.
$$
若一步只将 $p_i$ 降至 $p_i\sqrt u$，在两张图的单步配分比上得到 $0\le R_0-R_h\le R_0 p_i b_i$。代入同文 (4) 的递推，正场传播之前的一步损失至多 $p_i b_i C(i,j)$；保留相同的对角项下界 $c_*$ 和有限图余项控制，便是 (2)。

在临界齐次场的有限自由盒里，$\sup b_i\le h M+C M^{2+\eta}$，因为相邻点的同号二荷可增边至全格，再用[二荷上界 (1)](source.md#结论)。由 Ward 公式 $K$ 的最大行和至多 $M/h$。对 (2) 取最大行和，
$$
   \|C\|_\infty\le M/h+
           C_1(M^2+M^{3+\eta}/h)\,\|C\|_\infty .
$$
先固定 $h>0$ 送自由盒穷竭，零场行和无界。因此 $M^2+M^{3+\eta}/h\ge c$。由[临界正场的幂上界](../../large-charge/pinnedcharge.md#两个直接推论与限制)，$M(h)\le C h^\alpha$ 对某个 $\alpha>0$ 成立，故小场可吸收第一项，得到 (1) 的首式。

## 降温而保留磁化

写 $M_b(h)$ 为正场下逆温度 $b$ 的磁化。由[相位与磁化的逐边平方 (4)](../../large-charge/harmonic.md#保留有限频率的正场温度窗口)，
$$
        0\le h(M(h)-M_{\beta_\chi-t}(h))
                         \le 6t H\le C_2 t M(h)^{2+\eta},
 \qquad H=\langle\cos(\theta_0+\theta_{e_1})\rangle_h .
$$
故取足够小的常数 $c_0>0$，令
$$
               t(h)=c_0 h/M(h)^{1+\eta},
$$
就有 $M_{\beta_\chi-t(h)}(h)\ge M(h)/2$。由 (1) 首式，$t(h)\le C h^{2/(3+\eta)}$，趋于零。正场连续性使每个充分小的 $t>0$ 都可写成 $t=t(h)$，无需单调。由正场 Ward 和横向核随场下降，
$$
       \chi_0(\beta_\chi-t)\ge M_{\beta_\chi-t}(h)/h
                   \ge \frac{c_0}{2t} M(h)^{-\eta}.
$$
以临界上界 $M(h)\le C h^\alpha$ 代入 $h=t M(h)^{1+\eta}/c_0$，缩小 $\alpha$ 使 $\alpha(1+\eta)<1$，便可取
$$
                    \kappa=\frac{\alpha\eta}{1-\alpha(1+\eta)}>0 .
$$
这证明 (1) 的次式。

## 正边界和固定端柱

令 $X_R$ 为临界零场点积二点在 $Q_R$ 的和。由[有限半径比较 (1)](../../lee/equation.md#两个方向的比较)，有 $M(h)\le W_R+h X_R/2$。取 $h=c X_R^{-(3+\eta)/(2+\eta)}$，$c$ 足够小。结合[体积一臂上界](../../large-charge/arm.md#有限尺度结论)和固定倍率比较得
$$
 \boxed{\qquad W_R\gtrsim X_R^{-1/(2+\eta)},\qquad
        (1+\mathcal T_R) X_R^{(4+\eta)/(2+\eta)}\gtrsim R^3 .
       \qquad}                                                      \tag{3}
$$
这里 $W_R$ 是正固定边界的中心磁化，$\mathcal T_R$ 是长度 $2R+2$、横截面 $[-4R,4R]^2$、自由侧壁的两固定端相对角曲率。若某列曲率有界，该列已有 $X_R\gtrsim R^{3(2+\eta)/(4+\eta)}$，其中幂次严格大于 $3/2$。

最后取任一充分大曲率纪录 $T=\mathcal T_R\ge1$，$k=\lfloor R/4\rfloor$。由[全部半径的正边界幂上界](../../large-charge/pinnedcharge.md#两个直接推论与限制)以及较小半径的曲率至多为 $T$，
$$
    W_{\lfloor k/4\rfloor}\le C R^{-\epsilon},\qquad
    W_{\lfloor k/4\rfloor}^2\le C T X_R/R^3
$$
对某个 $\epsilon>0$ 成立。对第一项使用[硬边界二荷幂降 (1)](source.md#结论)右端的额外 $\eta$ 次幂，便有
$$
       U_k\le C R^{-\epsilon\eta}\,T X_R/R^3 .
$$
沿[中段降温](../../large-charge/pinnedcharge.md#保持原柱曲率及低荷谱)，每条普通边对曲率的导数至多为 $U_k$。故在中央 $2\lfloor R/2\rfloor+1$ 层内作任意逐边减弱，有
$$
 \boxed{\qquad
        \sum_{e\subset I}\Delta_e\le c R^{\epsilon\eta} R^3/X_R
      \quad\Longrightarrow\quad
         \mathcal T_R(\beta_\chi-\Delta)\ge T/2 .
       \qquad}                                                      \tag{4}
$$
每步重复同一表而每步总减量至多 $c' R^{\epsilon\eta}R^2/X_R$ 时，对应的低荷谱结论同样保留。特别所有边统一降低逆温度时可取 $c'' R^{\epsilon\eta}/X_R$。与[由窗口矩直接比较](cycle.md#固定端读数)相比，(4) 不再要求普通增长纪录。尚未由此排除无界曲率。
