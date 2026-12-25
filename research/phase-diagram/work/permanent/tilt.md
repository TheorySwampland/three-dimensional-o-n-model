# 乘平方长度后的中心化与复扰动

研究推导，待复核。本页及[远距离误差](distance.md)、[对称响应](symmetric.md)给出对称情形的一致估计。$\alpha>0$ 为实数，无需 $2\alpha$ 为整数。$G$ 为对称逆 $M$ 矩阵，按正对角合同归一化为 $G_{ii}=1$。标记集 $S$ 的大小记作 $s$，本页只用 $G$ 的这个主子矩阵。假设
$$
                         \alpha\ge2,\qquad s\le K\alpha ,
$$
其中 $K\ge1$ 固定，可以任意大。常数不依赖最小特征值或最小正条目。

## 中心化的因子

取对角变量 $T=\operatorname{diag}(t_i:i\in S)$。对称复矩阵 $B$ 在 $G$ 附近时定义
$$
 \mathcal W(B)=
     e^s \left.\left(\prod_{i\in S}\partial_{t_i}\right)
             \det(I-BT/\alpha)^{-\alpha}\right|_{T=-I}.             \tag{1}
$$
在实基点用正分支。若 $B=G$，这是
$$
       \mathcal W(G)=\mathbb E_G\prod_i f(Y_i),\qquad
       f(y)=y e^{1-y},\qquad
       \mathbb E_G e^{\sum_i t_iY_i}=\det(I-GT/\alpha)^{-\alpha}.
$$
这里的联合律存在于非负正交空间，下节直接构造。$2\alpha=N$ 为整数时可取 $N$ 个独立实高斯向量，协方差 $G$，按行取平方平均得到 $Y_i$。

**一致复邻域。** 给定 $K$ 及 $M\ge1$。存在 $\delta=\delta(K,M)>0$，若 $C$ 为复对称矩阵且
$$
  C_{ii}=0,\qquad |C_{ij}|\le M,\qquad
                    \max_i\sum_j |C_{ij}|\le\delta\alpha ,           \tag{2}
$$
则 (1) 在 $G+C$ 有从 $G$ 延拓的单值解析对数，且
$$
             |\log\mathcal W(G+C)|\le 2K+1 .                        \tag{3}
$$
可取开邻域使结论在 (2) 的边界仍成立。这是对中心化因子取对数，未把主行列式和各点的鞍值包括进来。

## 非负对角变量和有限桥

写 $D=G^{-1}$，$D=\operatorname{diag}(a_i)(I-P)$，$P$ 非负，谱半径小于一，因为 $\operatorname{diag}(a_i)^{-1/2}D\operatorname{diag}(a_i)^{-1/2}$ 正定。对 $t_i\le0$ 令 $L_{ii}=a_i/(a_i-t_i/\alpha)$，另记
$$
             G(T)=(D-T/\alpha)^{-1}.
$$
则
$$
 \det(I-GT/\alpha)^{-\alpha}=
      \left(\prod_i L_{ii}^{\alpha}\right)
      \exp\left(\alpha\sum_{n\ge1}
                \frac{\operatorname{tr}((LP)^n)-\operatorname{tr}(P^n)}n\right).
$$
前者为独立 Gamma 变量的变换，后者为复合 Poisson 的变换。每条有根闭路以 $\alpha/n$ 乘沿途 $P$ 的积作强度，每次出发在该点加一个独立的速率 $\alpha a_i$ 的指数时间。这就给出 $Y$。每个 $Y_i$ 单独为形状及速率都为 $\alpha$ 的 Gamma 变量。由 $\log y\ge1-1/y$ 及 Jensen 不等式，
$$
        e^{-2K}\le \exp[-s/(\alpha-1)]
                         \le\mathcal W(G)\le 1.                       \tag{4}
$$

若 $G_{uv}>0$，$G(T)_{uv}/G_{uv}$ 同样是非负向量的变换，称为从 $u$ 至 $v$ 的桥。直接展开 $(I-LP)^{-1}L\operatorname{diag}(a_i)^{-1}$，按路径归一化即可，最后一个点也加时间。只留 $t_i$ 时由秩一求逆得
$$
  \frac{G(T)_{uv}}{G_{uv}}
    =1+\frac{G_{ui}G_{iv}}{G_{uv}}
                            \big((1-t_i/\alpha)^{-1}-1\big).
$$
因此桥在 $i$ 的时间是零和速率 $\alpha$ 指数变量的混合，比例在 $[0,1]$ 内。$G_{uv}=0$ 时 $G(T)_{uv}=0$，直接丢掉相应项。

## 展开为链和圈

为避免对非整数分量假设 Gram 矩阵的正测度，引入纯代数记号 $\mathcal E_G$，以
$$
        \mathcal E_G \exp\operatorname{tr}(QH)
                      =\det(I-GH/\alpha)^{-\alpha}
$$
定义含形式矩阵 $Q$ 的矩和带对角指数的矩，方向 $H$ 不要求对称。以后 $H$ 在对角矩阵 $T$ 附近取值，$Q_{ii}$ 仍记作 $Y_i$。由导数或置换展开，
$$
  \mathcal E_G\!\left[e^{\operatorname{tr}(QT)}
                           \prod_{j=1}^{m'} Q_{u_jv_j}\right]
     =\det(I-GT/\alpha)^{-\alpha}
       \alpha^{-m'}\sum_{\pi\in\mathfrak S_{m'}}
         \alpha^{\#\mathrm{cyc}(\pi)}
                 \prod_{j=1}^{m'}G(T)_{u_jv_{\pi(j)}}.             \tag{5}
$$
例如把 $H$ 增加 $\sum_j z_j e_{v_j}e_{u_j}^{\mathsf T}$，约去对角行列式后对剩余行列式的对数用迹幂级数，每个圈给一个 $\alpha$。所以 (5) 的带权对角分布为若干个正测度的和，每个都是原 $Y$ 加上 $m'$ 份独立桥后再乘常数。总质量至多
$$
        \prod_{j=0}^{m'-1}(1+j/\alpha)\le (1+m'/\alpha)^{m'}          \tag{6}
$$
因为 $0\le G_{uv}\le1$，置换的圈权和可按插入新标记计算。

用行列式恒等式
$$
 \det(I-(G+C)T/\alpha)^{-\alpha}
   =\det(I-CT/\alpha)^{-\alpha}
           \mathcal E_G\exp\operatorname{tr}\big(Q T(I-CT/\alpha)^{-1}\big)
$$
在 $C=0$ 作 Taylor 展开。第一个因子取对数，第二个指数内留出 $\operatorname{tr}(QT)$。其余的幂级数在取 $\mathcal E_G$ 前都在一个指数内，给出两类成分。

* 一个 $r$ 槽圈，$r\ge2$。系数 $\alpha^{1-r}/r$，沿圈取 $r$ 条 $C$ 边，每个槽有一个 $t_i$。长度一由 $C_{ii}=0$ 消失。
* 一条 $r$ 槽开链，$r\ge2$。系数 $\alpha^{1-r}$，沿链取 $r-1$ 条 $C$ 边，首尾给一个 $Q$，每个槽有一个 $t_i$。

槽可重号。取 $m$ 个成分共 $h$ 槽时有 $2m\le h$，总系数至多 $\alpha^{m-h}/m!$，开链数 $m'\le m$。有序的大小和种类选择至多 $4^h$。若标号 $i$ 出现 $d_i$ 次，(1) 的操作恰把对角指数及全部 $t_i$ 换成 $\prod_i f^{(d_i)}(Y_i)$，同时保留开链端部的 $Q$ 乘积。理由是 $t_i$ 先作为 $Y_i$ 的导数作用于指数，再按 (5) 的测度计算。

## 长展开

以下只估有 $m\ge1$ 个成分的部分。记 $C_*$ 为可随行变化、只依赖 $K,M$ 的常数。任意 $y\ge0$ 有 $0\le f(y)\le1$ 及
$$
             |f^{(d)}(y)|=|y-d|e^{1-y}\le C_*^d\qquad(d\ge1).
$$
于是 (6) 给一个标号配置的期望上界 $C_*^h(1+h/\alpha)^m$。对各链和圈去掉闭圈的最后一边以 $M$ 估，选根有 $s$ 种，其余每条边用行和。长展开 $h>\sqrt\delta\,\alpha$ 对给定 $h,m$ 的和的绝对值至多
$$
 \begin{aligned}
   C_*^h\frac{\alpha^{m-h}}{m!}
           (1+h/\alpha)^m (K\alpha)^m
                      (\delta\alpha)^{h-m}
   &\le C_*^h\delta^{h-m}(1+\alpha/h)^m\\
   &\le C_*^h\delta^{h/4}.
 \end{aligned}                                                       \tag{7}
$$
这里及下文取 $\delta\le1$，用 $h^m/m!\le e^h$。

## 短展开和单次出现的标号

现 $h\le\sqrt\delta\,\alpha$。若有 $\ell$ 个标号恰好出现一次，则刚才的期望上界可改进为
$$
                    C_*^h(h/\alpha)^{\ell/2}.                       \tag{8}
$$
确实 $|f'(y)|\le e|y-1|$。在 (5) 每个归一化测度下，对各单次标号用 Hölder 不等式。$Y_i$ 原有的中心化 Gamma 变量的 $h$ 范数至多 $C_*\sqrt{h/\alpha}$，附加的时间被形状 $m'$、速率 $\alpha$ 的 Gamma 变量控制，其 $h$ 范数至多 $(m'+h)/\alpha$。前一界例如由指数矩得到尾界 $2\exp[-c\alpha\min(t,t^2)]$ 后积分。再用 (6) 即得 (8)。

把槽按标号分为 $v$ 组，有 $h-v$ 个重复槽，分组数至多 $2^h h^{h-v}$，按出现顺序选首次槽和其余各自的归属即可。原图变成 $v$ 个点上的图，无自环且无孤点，否则权为零。若有 $a$ 个连通分量，则 $a\le v/2$。每个连通分量沿生成树以行和求和，其余边只用 $M$。因此对固定 $h,m,v,\ell$ 的和有上界
$$
 \begin{aligned}
 C_*^h\frac{\alpha^{m-h}}{m!}
      (h/\alpha)^{\ell/2} h^{h-v}
                            \alpha^v\delta^{v/2}
   &\le C_*^h\delta^{v/2}
                (h/\alpha)^{h-v+\ell/2-m}
      \ \le\ C_*^h\delta^{h/8}.
 \end{aligned}                                                       \tag{9}
$$
最后的指数 $h-v+\ell/2-m\ge0$，因为 $h\ge2v-\ell$。若 $v<h/4$，该指数至少 $h/4$，若 $v\ge h/4$，用 $\delta^{v/2}$ 即可。

把 (7)、(9) 对参数求和，每层的多项式数目吸收到 $C_*^h$。总和随 $\delta$ 一致趋零，取小至低于 $e^{-2K}/2$。级数在略大的扰动范围仍绝对收敛，故给出的正是解析延拓。事实上 $I+(G+C)/\alpha$ 也可直接由 $\|C\|_{2\to2}\le\delta\alpha$ 判定可逆。由 (4) 取对数得到 (3)。
