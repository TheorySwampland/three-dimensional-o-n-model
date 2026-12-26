# 用重复配偶数检验同层交点与跨层接合的差

**原格推导，待复核。** 三维最近邻自由 XY，取 $\beta_\chi$，假定[非零全格距磁极限 W](../normalization.md)。采用[跨层接合](../conductance/crossing.md)的齐次正场及极限次序。写
$$
 \begin{gathered}
   z_x=e^{\mathrm i\theta_x},\qquad
   m=M(h),\qquad U=U(h)=\langle\cos 2\theta_0\rangle_h,\qquad
   \lambda=hm,\\
   P_{ij}=\langle\sin 2\theta_i\sin\theta_j\rangle_h,\qquad
   L_{ij}=\langle\sin 2\theta_i\sin 2\theta_j\rangle_h,\qquad
   \Theta_h=\frac{\lambda}{U^2}\sum_j L_{0j}.
 \end{gathered}
$$
沿任一场列 $s\to\infty$，令 $c_*a_s\le m\le\epsilon_0a_s$，$q=\lambda s^3\to0$。这里 $a_s,b_s$ 分别是[一荷、二荷的点单位](../arm/calibrate.md)，$\epsilon_0$ 固定充分小，$c_*>0$ 固定，故 $U\asymp b_s$。则
$$
 \boxed{\quad
      \sup_h\Theta_h<\infty
          \quad\Longrightarrow\quad
                  h\,\partial_h\log U(h)\longrightarrow0 .
       \quad}                                                        \tag{1}
$$
不需要预设一荷的磁化斜率。其实可以把 $\Theta_h$ 有界放宽为
$$
              \frac{\lambda}{U^4}
                     \sum_{|j|_\infty>s} L_{0j}^2=o(1).              \tag{2}
$$
确实 $\Theta_h$ 有界给出 (2)，见[跨层接合 (2)](../conductance/crossing.md#求和)。反向无需假定。

## 取样与二次量

先取体积 $V$ 的等边周期盒。下文有限图公式用相同字母表示环面量，带 $o(1)$ 的上界均先取 $V\to\infty$ 的上极限再取场列极限。物理角 $\theta=\alpha+\delta,\ \theta'=\alpha-\delta$ 来自两份独立同场图。在差层的实际开迹上写 $R_{\gamma,i}$ 为[单纯形份额](../amplitude/share.md)，和层用撇。给定重数及场腿标号 $n$，两层配对及份额独立同律。令
$$
 \begin{aligned}
  R_i&=\sum_\gamma R_{\gamma,i},&
  R'_i&=\sum_\eta R'_{\eta,i},&
  J_{\gamma,i}&=R_{\gamma,i}(R_i-R_{\gamma,i}),\\
  S_i&=\sum_\gamma J_{\gamma,i},&
  T_i&=R_i R'_i,&
  S&=\sum_i S_i,\qquad T=\sum_i T_i .
 \end{aligned}
$$
于是 $ES_i=U^2,\ ET_i=U$。记 $B_*$ 为两层实际端点匹配中共有的无序标号对数。关键是比较 $S/U^2$ 与 **$2T/U$** 的中心化量。

以 $C_{ij}=\langle\cos2\theta_i\cos2\theta_j\rangle_h$ 及
$\mathcal C=\lambda\sum_j(C_{0j}-U^2)/U^2$ 记纵向二荷矩和响应。由[交点二次量](../conductance/square.md#有限图)及[计数投影](../conductance/variance.md#两种局部取样)，
$$
   \frac{\lambda}{V}\operatorname{Var}(S/U^2)
             \le 2\mathcal C+o(1).
                                                                    \tag{3}
$$
具体地，给定 $n$ 的均值部分由所引计数投影直接给 $2\mathcal C$。给定 $n$ 的方差用所引交点二次量 (3)，近对取 $|i-j|_\infty\le s$。由该文 (4)，分盒后的近对和至多 $C V s^3 b_s^4$，归一后为 $O(q)$。远对即用 (2)。

另有有限图界
$$
   \frac{\lambda}{V}\operatorname{Var}(T/U)
                           \le\mathcal C/2 .                         \tag{4}
$$
确实，给定 $n$，一层两枚 $\cos 2\delta$ 插入的条件收缩至少是 $E[R_i R_j\mid n]$。这是[带号闭圈](../amplitude/share.md#不同开迹和两种重叠)中额外的同圈贡献非负，同点也成立。两层分别取此上界，得
$$
     E T_i T_j\le
        \langle\cos2\delta_i\cos2\delta_j
                      \cos2\alpha_i\cos2\alpha_j\rangle
                     = (C_{ij}+U^2)/2
$$
因为 $2\cos2\delta\cos2\alpha=\cos2\theta+\cos2\theta'$。

## 两次连接的余项在正弦中完全相同

当 $i\ne j$，有有限图恒等式
$$
 \boxed{\quad
    U C_{ij}-E S_iT_j
          = U L_{ij}-2 E\sum_\gamma J_{\gamma,i}R_{\gamma,j}R'_j .
    \quad}                                                         \tag{5}
$$

左侧的首项是 $\langle\cos4\delta_i\cos2\delta_j\cos2\alpha_j\rangle$，右侧的首项是 $\langle\sin4\delta_i\sin2\delta_j\cos2\alpha_j\rangle$。给定 $n$，和层均给 $E[R'_j\mid n]$。只需比较差层。两份收缩相减时，读的恰是 $\cos(4\delta_i+2\delta_j)$。在 $i$ 放四枚同号标腿，在 $j$ 放两枚同号标腿，两处符号相同。由 $e_+^{\mathsf T}e_+=0$，任何两枚标腿相接都给零。因此只剩三条不同的开迹，在 $i$ 标两条，在 $j$ 另标一条。按[纯荷匹配 (1)](../pulse/matching.md#无端色扰动)的一次一荷和一次二荷，或直接按该文的逐重数补配，总和为
$$
      E\left[\sum_{\gamma\ne\eta}
         R_{\gamma,i} R_{\eta,i}
          (R_j-R_{\gamma,j}-R_{\eta,j})\,\middle|\,n\right].
$$
这里每个有序对都被计算，故减项是两倍。与和层相乘即证 (5)。

[跨层接合 (4)–(5)](../conductance/crossing.md#将两份配对同时标记)给出
$$
          0\le U C_{ij}-E S_i T_j\le 2P_{ij} L_{ij}/m .
$$
由该文[求和估计](../conductance/crossing.md#求和)，上界对 $j\ne i$ 的和为 $o(U^3/\lambda)$。这一步不需 $\Theta_h$ 的常数界。为看近端也可直接用 $U L_{ij}$ 上盖，在 $0<|i-j|_\infty\le A s$ 付 $C_A U s^3 b_s^2$。远端由 $L_{ij}\lesssim U^2/A$ 和 $h\sum_j P_{ij}=2U$ 付 $O(U^3/(\lambda A))$。固定 $A$ 后先取场列，再送 $A$ 到无穷。对角项在 (5) 之外，只用 $0\le E S_i T_i\le U^2$ 和 $U C_{ii}\le U$，因 $\lambda/U^2\to0$ 足够。故
$$
  \frac{\lambda}{V}\operatorname{Cov}(S/U^2,T/U)
          =\mathcal C+o(1).
$$
联立 (3)–(4)，$\mathcal C$ 的系数恰为 $2+4/2-4=0$，得到
$$
   \boxed{\quad
      \frac{\lambda}{V}\operatorname{Var}
                        \left(S/U^2-2T/U\right)=o(1).
        \quad}                                                      \tag{6}
$$

## 取同一对端点的系数

有限图中令撇表示 $U(th)$ 对 $t$ 在一处的导数。写 $J_\gamma^*$ 表示差层开迹 $\gamma$ 的两个场端在和层仍配成一对的指示。用 $p_\gamma$ 表其给定 $n$ 及差层的条件概率。定义
$$
     F_\gamma=\frac{\lambda}{U^2}\sum_i J_{\gamma,i},\qquad
     G_\gamma=\frac{\lambda}{U}\sum_i R_{\gamma,i}R'_i,\qquad
     E_*f=\frac{1}{V\lambda}E\sum_\gamma f_\gamma .
$$
由[同终点消失](../conductance/alternate.md#要用的下尾与结论)和[已得的分支下尾](../antibubble/tail.md)，$E_* J_\gamma^* F_\gamma=E_*p_\gamma F_\gamma=o(1)$。由[跨层接合 (2)](../conductance/crossing.md)及 (2)，$E_*(G_\gamma-F_\gamma)^2=o(1)$。故
$$
      E_* J_\gamma^* G_\gamma=o(1).                                \tag{7}
$$
这里保留实际的重复事件。$G_\gamma$ 涉及第二层，不能将 $J_\gamma^*$ 直接换成 $p_\gamma$。

现在[同终点恒等式 (3)](../conductance/contact.md#二次谐波的场强导数)给
$$
  \frac1V\operatorname{Cov}(S/U^2,B_*)
        =\frac{U''}{U}-\frac{(U')^2}{U^2}+o(1).
                                                                    \tag{8}
$$
所引公式中的 $B$ 正是 $B_*$ 给定 $n$ 与差层后的期望，故可用于 $S$。

对另一项，将两份物理场改为 $h(1-t),h(1+t)$，取 $t^2$ 的系数。这次标记 $\cos2\delta_i\cos2\alpha_i$。物理期望为 $[U((1-t)h)+U((1+t)h)]/2$，故系数是 $U''/2$。两层各有一枚二腿对角标记，端色沿每条开迹不变，经标记时第二色多一负号。闭圈只标一次为零。因此改色的两枚端点必须在两层都配成一对。对每个这样的重复对，以 $\gamma,\eta$ 表示两层相应的迹。在给定配对下扣除无标记配分的二次项以前，贡献为
$$
         (R_i-2R_{\gamma,i})(R'_i-2R'_{\eta,i}).
$$
这里按单纯形取均值，两层可独立取。减去 $R_iR'_i$ 后余量的相反数介于零与 $2R_{\gamma,i}R'_i+2R_iR'_{\eta,i}$ 之间。因此由对称性，
$$
       0\le \frac1V\operatorname{Cov}(T/U,B_*)-\frac{U''}{2U}
                  \le 4 E_* J_\gamma^* G_\gamma=o(1).              \tag{9}
$$

最后 $\operatorname{Var}(B_*)\le C V\lambda$ 在所用极限下一致成立。用[计数矩阵的四次系数](../conductance/variance.md#计数矩阵)即有
$$
           \operatorname{Var}(B_*)+2E C_4
              =V\lambda\left(a+\frac{h^3M'''(h)}{6m}\right),
                 \qquad a=hM'(h)/m ,
$$
其中 $C_4$ 为长度四交替圈的数目，此处 $M'''$ 是普通场导数。由[右半平面估计](../conductance/frequency.md#终点方差的必要下界)，$M(hz)/m$ 在一附近固定复盘上一致有界，Cauchy 给所需上界。故由 (6) 对 $B_*$ 用 Cauchy，(8) 减去两倍 (9) 给 $(U'/U)^2=o(1)$。

对固定正场，所用物理矩可按[周期极限](../conductance/frequency.md#扣除场端的电阻)传到全格。$U$ 的导数也可直接用 $U=1-2\langle Y_0^2\rangle_h$ 和[复场界 (2)](../../lee/slit.md#复场的一致有界性)作正规族传递。故得到 (1)。
