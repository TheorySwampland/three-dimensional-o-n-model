# 用两圈的余图配分比控制二次跳变

**研究推导，待复核。** 用[两色差](contrast.md)的有限图、$\mathcal L_P$ 和 $V,\delta,\chi_v=v\cdot L$。令
$$
 e(v,w)=\int\delta(L)\chi_v(L)\chi_w(L)\,d\mathcal L_P,\qquad
 q(v)=\int\delta(L)^2\chi_v(L)\,d\mathcal L_P ,
$$
均取非负势。令 $Z$ 表示实际平方半径的 XY 真空配分，取任一逐项非负对称阵 $\Xi$ 满足
$$
         \partial_{P_i}\partial_{P_j}\log Z(S)\le\Xi_{ij}
                         \qquad (0\le S\le P).
$$
此式指在变量 $S$ 处取平方半径坐标的导数。再取非负对称阵 $H$，逐项上界所有这些 $S$ 的 $\int L_i L_j\,d\mathcal L_S$。则
$$
 \boxed{\quad q(v)^2\le
    \operatorname{Var}_{\nu_P} T\ V(P)\,[2e(v,v)+e(v,\Xi H v)] .
 \quad}                                                             \tag{1}
$$
这里可以使用 $\operatorname{Var}_{\nu_P} T\le 3 V(P)^2$。与单色协方差比较不同，(1) 只需要上界两圈的增强。它有显式的两点平方和损失，尚未得到不带这一损失的估计。

## 两圈

取上页 Poisson 表示中第二色圈的读数和 $N_w$，$w(L)=\chi_v(L)\delta(L)$。给定 $P$，有
$$
    -2\operatorname{Cov}(T(A),N_w)=q(v)
$$
由[单色测试 (3)](variation.md#二次跳变是单色测试)。在总时间为 $P$ 的条件下分别指定一枚圈及有序两枚不同圈，用[两色差的证明](contrast.md#证明两色差)得到
$$
 \begin{aligned}
 4\operatorname{Var}N_w
   ={}&2\int w^2 d\mathcal L_P\\
    &+\iint w(L)w(M)
      \left[\frac{Z(P-L-M)}{Z(P)}
        -\frac{Z(P-L)Z(P-M)}{Z(P)^2}\right]\,d\rho(L)d\rho(M).
 \end{aligned}                                                       \tag{2}
$$
这里 $w=0$ 于 $L\not\le P$。可先取连续且紧支、在零附近为零的固定函数为读数。在 (2) 和协方差公式中只用条件化之后的积分值，对几乎处处的 $P$ 应用 Cauchy–Schwarz 后，两侧的积分随正 $P$ 连续，遂得到每个正 $P$ 的不等式。再对目标 $P$ 取所写 $w$，按 $0\le w\le V(P)\chi_v$ 控制，在有限时间盒中作逼近。任一含正坐标固定值的超平面在 $\rho$ 下都是零集。零半径点可预先删去。

若 $L+M\not\le P$，则方括号非正。否则对 $g(s,t)=\log Z(P-sL-tM)$，有 $\partial_s\partial_t g\le L^\mathsf T\Xi M$。故由 $1-e^{-a}\le a$，方括号至多
$$
          \frac{Z(P-L-M)}{Z(P)}\, L^\mathsf T\Xi M .
$$
右侧配分比和两个 $\rho$ 组成
$d\mathcal L_P(L)\,d\mathcal L_{P-L}(M)$。用 $w(M)\le V(P)\chi_v(M)$ 积分第二枚圈，双重积分至多
$$
     V(P)\int w(L)\,L^\mathsf T\Xi H v\,d\mathcal L_P(L)
                  = V(P)e(v,\Xi H v).
$$
(2) 第一项不超过 $2 V(P)e(v,v)$，再作 Cauchy–Schwarz 得 (1)。

## 格点取值

三维格点上 $P\le1$，有限图耦合被全格最近邻 $\beta_\chi$ 控制。可取
$$
       \Xi_{ij}=C G_{\rm lat}(i-j)^2,\qquad
       H_{ij}=K_{\rm lat}(i-j)
$$
其中 $K_{\rm lat}$ 是二荷二点。$H$ 的说法在非对角由[无根圈二访 (1)](../interior/loop.md#不指定根的正测度)换成绝对时间再用 Ginibre 得到，实际有系数 $1/2$；对角用 $L_i^2\le L_i$ 即可。

为证 $\Xi$ 的取法，令 $p_i=\sqrt{S_i}$，$C_{ia}=s_i\cdot s_a$ 用单位自旋，$G^p_{ia}=\langle C_{ia}\rangle_{pJp}$。若 $|i-j|_1>2$，混合导数为
$$
   \sum_{a\sim i,b\sim j}\frac{J_{ia}J_{jb}p_a p_b}{4p_i p_j}
               \operatorname{Cov}_{pJp}(C_{ia},C_{jb}).
$$
按[复 Wick 上界](../../sector/matching.md)，把两个余弦展开为四个电荷矩后，减去直配项，协方差至多
$(G^p_{ij}G^p_{ab}+G^p_{ib}G^p_{aj})/2$。
对任意不同 $u,w$，有 $G^p_{uw}\le C p_u p_w G_{\rm lat}(u-w)$。确实在正流分子中，每端至少用一次相邻的边，提出两个半径再把这两点半径放大至一，真空配分只变有界倍数，最后对其余边用 Ginibre。由[普通同号三角](../../switch/background.md#定理)，平移一两步的全格值至多变有界倍数。于是得到上述上界。

若 $|i-j|_1\le2$，先给定其余自旋，积分两个点（同点时只积分一点）。所得正函数在实平方半径 $[0,1]$ 上有统一正下界，至二阶导数有统一上界。的确在半径变量上为偶整函数，在任意固定复圆盘上一致有界，可用 Cauchy 估计。对其余自旋积分后对数的相应导数仍有统一上界，故调大 $C$ 即可。

例如在直径不超过 $R$ 的有限图中取 $v$ 为全图正常数，有
$$
 q(v)^2\lesssim V(P)^3 e(v,v)
      \left(1+\sum_{|z|\le R}G_{\rm lat}(z)^2
                    \sum_{|z|\le R}K_{\rm lat}(z)\right).
$$
只在小窗施加时间势时，(1) 中的第二个探针 $\Xi H v$ 可在窗外也非零，不能直接套用最后一个常数窗式。
