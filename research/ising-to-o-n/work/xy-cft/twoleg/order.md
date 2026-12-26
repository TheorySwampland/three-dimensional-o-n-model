# 宽度轮廓加上线性项后保序

**有限图及原格推导，待复核。** 沿用[坏纪录轮廓](profile.md)。在固定荷数比较不同宽度时，逐点单调的是未除体积的窗增量。证明只需有限图的两个同号外源，可给两端不同的权。

## 有限图的相邻阶比

任意有限零场铁磁 XY 图，取非负权 $u,v$，设
$$
         A=\sum_i u_i z_i,\qquad B=\sum_i v_i z_i,\qquad
         H_j(u,v)=E[A^j\bar B^j],\qquad H_0=1 .
$$
则对固定 $j\ge1$，
$$
       \boxed{\qquad H_j(u,v)/H_{j-1}(u,v)
                \text{ 随两组权分别逐点不减。}\qquad}              \tag{1}
$$
只在分母正时使用。若有分母为零，使用交叉相乘的比较。消去各固定阶的正系数后结论相同。

用[多元稳定逼近](../../large-charge/uniformtilt.md#保留两侧的交错)中有源配分的实多项式 $L_n(X,Y)$。它是右半平面稳定的，系数非负，每项 $X,Y$ 总次数相同，常数项归一为一。紧集上一致趋于
$$
                     E\exp\left(\sum_i X_i z_i+Y_i\bar z_i\right).
$$
先设 $u,v$ 逐点正。写
$$
           L_n(su,sv)=P(s^2),\qquad
           P(x)=\prod_{\ell}(1+\lambda_\ell x),\quad
                      \lambda_\ell>0 .
$$
确实 $P(s^2)$ 为偶函数且右半平面无零点。对非负方向 $w$，以 $\dot P$ 表改变 $u$ 为 $u+\epsilon w$ 的导数。下式是实系数奇有理函数，在右半平面内实部非负，
$$
          R(s)=\frac{\dot P(s^2)}{s P(s^2)}
              =\frac{\partial_z L_n(su+zw,sv)|_{z=0}}{L_n(su,sv)} .
$$
固定这样的 $s$，多项式 $L_n(su+zw,sv)$ 在 $\Re z\ge0$ 无零点，故在零处的对数导数实部非负。$R$ 的极点只能在虚轴，零点 $s=0$ 为可去点。每个真极点为单极点且留数实正，因取极点右半邻域内各方向接近，只有这类主部能使实部非负。又因 $u$ 逐点正，$\deg\dot P\le\deg P$，故 $R(s)=O(1/s)$。配合共轭极点作部分分式给出
$$
             \dot P(x)=
                  \sum_\ell c_\ell x \frac{P(x)}{1+\lambda_\ell x},
                  \qquad c_\ell\ge0 .
$$
有重根时将对应极点项的系数全放在一次出现上即可。

置 $e_j=[x^j]P(x)$、$e_j^{(\ell)}=[x^j]P(x)/(1+\lambda_\ell x)$，负下标取零。对 $e_{j-1}e_j>0$，
$$
       \frac{\dot e_j}{e_j}=
           \sum_\ell c_\ell
              \frac{e_{j-1}^{(\ell)}}
                   {e_j^{(\ell)}+\lambda_\ell e_{j-1}^{(\ell)}}
                       \ \ge\ \frac{\dot e_{j-1}}{e_{j-1}} .
$$
因删去一项后的初等对称多项式序列对数凹，每个分式都随 $j$ 不减。故比值沿非负方向不减。对 $v$ 同理。令 $n\to\infty$ 时 $e_j\to H_j/(j!)^2$，再由连续性允许零权，即得 (1)。

## 原格结果

取[双团与镜面](angle.md)的 $U_t$，反射面固定为 $h$。宽度 $1\le t\le u\le h/C_*$，记 $n_t=|Q_t|$，$F_j(t,u)=E_\infty[U_t^j\vartheta_h\bar U_u^j]$。用 $R_j(t)=a_h N_{j-1}(t)/N_j(t)$，令
$$
                S_j(t,u)=g_h F_{j-1}(t,u)/F_j(t,u).
$$
对两个未归一体窗先在有限图应用 (1)，再取自由穷竭，有
$$
       \frac{R_j(u)^2}{n_u^2}
          \ \le\ \frac{S_j(t,u)}{n_t n_u}
          \ \le\ \frac{R_j(t)^2}{n_t^2} .                           \tag{2}
$$
两端只有一处窗增加也有相应比较。特别在[轮廓 (1)](profile.md#同一张表上的轮廓)中，对每个固定 $j$，
$$
              \alpha\ \longmapsto\ \mu_j(\alpha)+3\alpha
                   \quad\text{不减。}                               \tag{3}
$$
这条限制中斜率三不随 $j$ 改变。

再写 $\rho_j=F_j/(N_j(t)N_j(u))$，$\rho_0=1$。由 $S_j=R_j(t)R_j(u)\rho_{j-1}/\rho_j$，
$$
        \left|\log\frac{\rho_j(t,u)}{\rho_{j-1}(t,u)}\right|
                    \le \log\frac{n_u R_j(t)}{n_t R_j(u)} .        \tag{4}
$$
也就是说，不同荷数的角度费用之差受调整后的增量差控制，未限制角度费用本身可以累积的总量。
