# 中性点簇缩小时的有限部分

**研究推导，待复核。** 对[单点有限部分](../match/part.md#单点减除)给一个小间隔公式。保留原 GG 的任意固定实质量 $t$，允许在固定实紧段内变动。不需小密度的临界假设。本页先用连续代价 $A(t,\cdot)$，不把宏观距离与格距直接交换。

## 结论

记 $C=e^2/(4\pi^2)$，$Q(v)=|v|^2/(2C)$，$J_t(v)=A(t,v)-Q(v)$，$\lambda=\sqrt{4\pi}\alpha$，$\alpha=\eta(3/2)/(4\pi)$。对非零实荷 $b$ 设
$$
      g_b(x)=\frac{b x}{4\pi |x|^3},\qquad
      j_t(b)=\int_{|x|<1}
                 [J_t(g_b(x))-\lambda |g_b(x)|^{3/2}]\,dx .
$$
这是[径向有限常数](radial.md#结论) $\mathcal R_t(b,1)$。取固定有限个互异点 $z_i$ 和非零实荷 $b_i$，$\sum_i b_i=0$。令
$$
     \rho_r=\sum_i b_i\delta_{r z_i},\qquad
     V_r=\sum_i g_{b_i}(\,\cdot-r z_i).
$$
以 $P(V_r)$ 表[无质量行列式中的三半次有限部分](../determinant/field.md#结论)。定义
$$
  \mathcal C_r=
    \sum_{i<j}\frac{b_i b_j}{4\pi C r|z_i-z_j|}
       +\sum_i\frac{b_i^2}{8\pi C}
       +\lambda P(V_r)-\sum_i j_t(b_i).
$$
缩放给 $P(V_r)=P(V_1)+\sum_i |b_i|^{3/2}\log r/\sqrt{4\pi}$。则当 $r\downarrow0$，某个固定 $m$ 使
$$
    \boxed{\quad
       D_{\rho_r,t}:=\min_v\mathcal I_{\rho_r}(v)
           =\mathcal C_r+O(r^{1/3}(1+|\log r|)^m).
     \quad}                                                         \tag{1}
$$
对 $b,-b$ 间距 $r$，右端主式为
$$
         -\frac{b^2}{4\pi C r}+\frac{b^2}{4\pi C}
                            +\lambda P(V_r)-2j_t(b).
$$
更精确地，有支在 $B_{2r^{4/9}}$ 中的场 $V_r^c$，散度仍为 $\rho_r$。对任一无散 $u\in L^2(\mathbb R^3)$，两边的费用同时有限或同时为无穷，有限时
$$
  \left|\mathcal I_{\rho_r}(V_r^c+u)-\mathcal C_r
                                      -\int A(t,u)\right|
     \le K r^{1/3}\big[(1+|\log r|)^m+\|u\|_2+\|u\|_2^{3/2}\big].
                                                                    \tag{2}
$$
常数可对点数有界、位置及荷量在紧集、点距与荷模有固定正下界的表共用。因而任一有界实 Schwartz 窗族满足
$$
      \mathcal L_{\rho_r}(F)+\mathcal C_r
          =\mathcal L_0(F)+O_F(r^{1/3}(1+|\log r|)^m),
        \qquad
      \mathcal L_0(F)=\sup_{\operatorname{div}u=0}
                       \left\{\int F\cdot u-\int A(t,u)\right\}.
                                                                    \tag{3}
$$
在扣掉 $\mathcal C_r$ 后，按 $v=V_r^c+u$ 移回无散空间的费用也在 $L^2$ 弱拓扑下 $\Gamma$ 收敛到真空费用。

## 截断 Coulomb 场

置 $R=r^{4/9}$。在 $|x|\ge R$ 有 $|V_r(x)|\le K r |x|^{-3}$。将 $V_r$ 在 $B_R$ 外、$B_{2R}$ 内截到零，作[球面无散修正](../match/part.md#试场逼近)。具体地，$s=|x|$，取径向切口 $\chi(s)$ 从一降到零，$|s\chi'(s)|\le K$。因逐球面通量为零，在壳内取
$$
      V_r^c=\chi V_r-s\chi'(s)
                    \nabla_{S^2}\Delta_{S^2}^{-1}(V_r\cdot\omega),
            \qquad \omega=x/|x|.
$$
内球保留 $V_r$，外面置零。由球面逆的一阶核绝对可积，
$$
 \begin{aligned}
        |V_r^c|&\le K r R^{-3}\quad(R\le |x|\le2R),\\
        \|V_r^c-V_r\|_2&\le K rR^{-3/2}=K r^{1/3},\\
        \|V_r^c\|_1&\le K r(1+|\log r|).
 \end{aligned}                                                     \tag{4}
$$
最后一式在 $|x|\le K_0r$ 用各点的平方反比，在其余部分用中性衰减。

## 平方项

写 $w=V_r^c-V_r+u$。对任一无散全空间 $L^2$ 场 $w$，$V_r$ 与 $w$ 在挖去各点半径 $\delta$ 球后的内积趋零。逐点单独挖该球时，剩余的单荷场是内端截平、外端可以在梯度二阶范数中截断的梯度。再挖其他球产生的损失趋零。两点 Coulomb 交叉内积是 $b_i b_j/(4\pi r|z_i-z_j|)$，由分部积分得出。因[单点费用](../match/part.md#单点减除)减的是每个纯径向场在 $\delta$ 至一之间的能量，故平方部分精确为
$$
      \sum_{i<j}\frac{b_i b_j}{4\pi C r|z_i-z_j|}
              +\sum_i\frac{b_i^2}{8\pi C}
              +\frac{\|w\|_2^2}{2C}.
$$
由 (4)，末项改为 $\|u\|_2^2/(2C)$ 的误差至多 $K r^{1/3}(\|u\|_2+r^{1/3})$。

## 余项

先只取 $V_r^c$。令 $E_t(v)=J_t(v)-\lambda|v|^{3/2}$。由[三半次项的幂次误差 (2)](mesh.md#结论)及[小密度界](growth.md#结论)有
$$
       |E_t(v)|\le K(|v|+|v|^{4/3}\log^m(2+|v|)).
$$
因此
$$
       \int_{B_{2R}} |E_t(V_r^c)|
                             \le K r^{1/3}(1+|\log r|)^m.           \tag{5}
$$
在 $|x|\le K_0 r$ 内用各点至多平方反比，再在以 $r$ 为单位的坐标上积分。每点的 $|x|^{-8/3}$ 乘对数幂可积。外段用 $K r |x|^{-3}$，其 $4/3$ 次积分至多 $K r^{4/3}\int_{K_0r}^{2R}s^{-2}ds\le Kr^{1/3}$，对数至多 $K(1+|\log r|)$。一次项用 (4)。再由中性衰减，
$$
   \int_{|x|>R}(|V_r|^{3/2}+|V_r^c|^{3/2})
                                          \le K(r/R)^{3/2}.
$$
这说明三半次积分的有限部分从 $V_r^c$ 换回 $V_r$ 的误差也是低阶。逐点扣除的余项中，每端恰有 $j_t(b_i)$ 和 $\alpha |b_i|^{3/2}\log(1/\delta)$ 加消失误差。由 (5) 得 $V_r^c$ 上的余项有限部分为 $\lambda P(V_r)-\sum_i j_t(b_i)+O(r^{1/3}(1+|\log r|)^m)$。

加回 $u$ 时，在 $B_{2R}$ 外只剩 $J_t(u)$。在该球内由[余项的斜率](growth.md#余项的斜率)及 Hölder，
$$
 \begin{aligned}
 &\int_{B_{2R}}
      |J_t(V_r^c+u)-J_t(V_r^c)-J_t(u)|\\
 &\qquad\le K\left[
        (R^{3/2}+\|V_r^c\|_1^{1/2})\|u\|_2
                                  +R^{3/4}\|u\|_2^{3/2}\right].
 \end{aligned}
$$
因 $R^{3/4}=r^{1/3}$，结合 (4) 和平方部分得到 (2)。费用同时有限由[端部判准](../match/part.md#单点减除)及有界域上 $A(t,u)$ 的可积性得到。反之，任何有限费用场也都能写成 $V_r^c+u$，相应 $u$ 全空间平方可积且无散。

最后，$\int A(t,u)\ge\|u\|_2^2/(2C)$，故 (2) 在任何固定有界窗族的近极小化中只需 $u$ 取在同一二阶范数球内。$V_r^c(F)$ 由 (4) 为 $O_F(r(1+|\log r|))$。这就证明 (1)、(3)。在每个二阶范数有界球内，(2) 的误差一致趋零，真空费用凸且弱下半连续，取常列即给恢复序列。这证明所称 $\Gamma$ 收敛。
