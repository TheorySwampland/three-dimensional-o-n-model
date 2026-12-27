# 在互补次数的零场分布上平均条件小场，再比较一切有号径向改权

**研究推导，待复核。** 接[两块反向格条件](counts.md)和[两块差的凸序](balance.md)，使用[小场转动](../allowance/turn.md)中的一阶比较。取 $N\ge5$。本页只收两块平方长度或互补平方长度上的一次运输费用。后验改权任意，不要求对数密度光滑或坐标单调。考虑有体积的微扰时，场可以加到全图；互补次数仍按**原零场分布**平均。

## 有限图的逐表估计

固定任意有限图、给定互补到访表 $M=m$。用 $x,y,r,b$ 如[互补长度的对数](slack.md)，允许任意 $b_i>0$。取 $H_i\in[0,1]$，只沿第一块的一根实轴 $X$ 加 $\sum_i H_i X_i$ 场，记
$$
                   m_i(H;b)=E_b^X X_i .
$$
$E_b$ 不加场，$E_b^Y$ 表示将同样的场加到另一块的一根实轴 $Y$。取任意 $w_i\ge0$，$s>0$ 满足
$$
                    2s w_i(1+b_i)\le c H_i^2 .                       \tag{1}
$$
$c>0$ 为数值常数。令 $d_i=x_i-y_i$，则
$$
      \boxed{\qquad
       \log E_b\exp\left(s\sum_iw_i d_i\right)
                    \le s\sum_iw_i\,m_i(H;b).
            \qquad}                                                \tag{2}
$$

若 $\lambda$ 为 $(x,y)$ 的零场条件律，$\rho\ll\lambda$ 任意，有
$$
   \boxed{\quad
    \inf_\pi E_\pi\sum_i w_i(|x_i-x_i'|+|y_i-y_i'|)
       \le 2\sum_iw_i\,m_i(H;b)+\frac{D(\rho\Vert\lambda)}s ,
           \quad}                                                  \tag{3}
$$
其中两端为 $\rho,\lambda$。同一式适用于只比较 $r$ 的改权及费用 $\sum_iw_i|r_i-r_i'|$。不必保持 $x+y$ 不变。

## 给第二块的场怎样压低第一块

令 $F=\sum_i w_i x_i$。在 $x$ 的边缘上，以 $\lambda_{\pm}$ 表 $\exp(\pm2sF)$ 的归一化改权，$\lambda_X,\lambda_Y$ 表上述实场的两端。则
$$
                       \lambda_Y\preceq\lambda_-
                             \preceq\lambda_+\preceq\lambda_X .      \tag{4}
$$
$x$ 的零场边缘有格条件，因为[长方体上的两块密度](counts.md#格条件所用的变量)满足格条件，且积分保留格条件。第一块角配分 $H_2(x)$ 加场后记为 $H_2^H(x)$。有
$$
        \partial_{x_i}\log\frac{H_2^H(x)}{H_2(x)}
                                  \ge c H_i^2 .
$$
事实上角边平均的增量均非负，仅场本身就给
$H_i\langle\cos\theta_i\rangle_H/(2\sqrt{x_i})$，由圆周 Ginibre 至少是孤立点的值，下界在所给的场范围内成立。这得 (4) 右端。

在 $x$ 给定时，将第二块写成 $y_i=(1-x_i)t_i$，先验 $t_i$ 是独立 $\operatorname{Beta}(1,b_i)$。记先验为 $\sigma$，并置
$$
        Q_H(v)=\int H_2^H(vt)\,d\sigma(t),\qquad v=1-x .
$$
第二块场对第一块边缘的似然比正比于 $Q_H(v)/Q_0(v)$。以 $E_{H,v}$ 表按被积函数改权，
$$
 \begin{aligned}
       \partial_{v_i}\log\frac{Q_H(v)}{Q_0(v)}
        &\ge c H_i^2 E_{H,v}t_i+
        (E_{H,v}-E_{0,v})[\,t_i\partial_{y_i}\log H_2(vt)\,]\\
        &\ge c H_i^2/(1+b_i).
 \end{aligned}
$$
方括号递增，用到不同点的 Ginibre 和同点关于 $\log y_i$ 的凸性。$H_2^H/H_2$ 递增，$E_{0,v}$ 有格条件，故第二项非负。$H_2^H$ 递增还给 $t_i$ 的先验均值下界。这就证明 (4) 左端。这里的 $1+b_i$ 用来允许任意大的已知来访数。

用 Cauchy、交换 $x,y$ 和 (4)，有
$$
 \begin{aligned}
    \log E_b e^{s\sum w_i d_i}
        &\le\tfrac12(\log E_b e^{2sF}+\log E_b e^{-2sF})\\
        &\le s(E_b^X F-E_b^Y F)
          =s\sum_i w_i E_b^X d_i .
 \end{aligned}
$$
最后 $E_b^X d_i=E_b^X(X_i^2-Y_i^2)\le E_b^X X_i$。确实在 $X,Y$ 间共同转动，对 $X_iY_i$ 与 $Y_i$ 分部，分别得到
$$
       E_b^X(X_i^2-Y_i^2)=\sum_j H_j E_b^X X_i Y_iY_j,
       \qquad E_b^X X_i=\sum_j H_j E_b^X Y_iY_j.
$$
给定全部 $X$ 和四轴的逐点总长后，$Y$ 属于余下三维零场图，条件二点非负，且 $X_i\le1$。另一对没有加场的实轴二阶矩相同。得 (2)。

对 (3) 的费用任一 Lipschitz 常数为一的测试 $h$，用[凸序 (1)](balance.md#由正关联得到凸序)，先与独立副本作差。由 (2) 和 $d$ 的反号对称，
$$
               \log E_b e^{s(h-E_b h)}
                            \le 2s\sum_iw_i m_i(H;b).
$$
熵变分式及一次运输对偶给出 (3)，确定为零的权只须投影。只改权互补平方长度时可将改权按原后验提升，熵不变。

## 在零场的到访表上平均

取三维最近邻零磁化点和原偶周期，$H_i=H$ 遍及全部位置。一次性确定 $M$ 的零场律 $\mathcal P_0$。令
$$
       p_b(H)=|\Lambda|^{-1}\log E_b e^{H\sum X_i}
$$
是留在该表上的条件增压，$p(H)$ 为真实球面的增压。由平移、凸性和 Jensen，
$$
     E_{\mathcal P_0}m_i(H;b)
       =E_{\mathcal P_0} p_b'(H)
       \le H^{-1} E_{\mathcal P_0}p_b(2H)
       \le H^{-1}p(2H).
$$
确实 $p_b(H)\ge0$，而对条件配分比取零场 $M$ 平均恰好是原球面配分比。由[零磁化点的小场上界](../sampling/sparse.md#任意点集上的全自旋输运)有某个 $\eta>0$ 使
$$
               \limsup_{\Lambda}
                    E_{\mathcal P_0} m_i(H;b)\le C H^\eta .
                                                                    \tag{5}
$$
没有将零场 $M$ 分布替换成有场 $M$ 分布。

举例取 $S$ 中 $n$ 个位置，$\rho_m$ 为每张表上任意改权，平均相对熵至多 $D$，平均始终按 $\mathcal P_0$。给定 $K\ge2$，在 $b_i\le K$ 的所读位置取 $w_i=1$，其余取零，$s=cH^2/(2(1+K))$。在大周期极限内可使
$$
 \boxed{\quad
      \frac1n E_{\mathcal P_0} E_\pi
             \sum_{i\in S}(|x_i-x_i'|+|y_i-y_i'|)
         \le C\left(H^\eta+\frac{K D}{n H^2}
                            +e^{-cK\log K}\right).
           \quad}                                                  \tag{6}
$$
最后一项来自给定位置的来访次数尾，见[普通访问数的单点截断](../centerlift/erase.md#普通访问数的单点截断)。也可直接将该点所有邻边乘 $e^{v/2}$，原配分增加至多 $\exp(C_\beta e^{v/2})$，互补次数不超过总次数。$b_i$ 的固定平移并入常数。$M$ 的支撑可数，可逐表选择近优耦合。特别 $D=o(n)$ 时右侧可趋零。

本页只在零场次数边缘不变时比较同一张表上的条件改权，(6) 仍有体积代价。它不允许在改权后直接假定 $M$ 的边缘仍是 $\mathcal P_0$。
