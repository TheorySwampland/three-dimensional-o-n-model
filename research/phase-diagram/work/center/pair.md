# 平均的同号荷下界与整列估计合用

**研究推导，待复核。** 取[第二端点的电流估计](column.md)的易平面图，$N\ge4$。进一步把第一端点上需要逐个检验的同号荷下界改为平均下界，能推到更小的磁化。设
$$
  M=\mu X_i,\quad A=\mu(X_i^2-W_i^2),\quad
  B=\frac{hM}V\operatorname{Var}_\mu\sum_iY_i^2 .
$$
常数沿用[两种强度](sensitive.md)，$\ell=\log(2/h)$。设 $u$ 充分小，$\delta=u^{10^{-6}}$。则
$$
   \boxed{\qquad
    u^{8/5}\le M\le 2u,\quad A\le 2u^4,\quad
       u^{40}\le h\le M u^{18}/\delta
      \quad\Longrightarrow\quad B\le C u^8\delta+o_V(1).
                 \qquad}                                           \tag{1}
$$
只需 $\beta$ 的固定正紧范围、$0\le s\le1$。这里还未覆盖 $M$ 小到 $u^2$ 的段落。

## 以横向二点为参数的双向次高斯估计

固定稀疏高斯记录。条件量用尖括号，$m_i=\langle X_i\rangle$，$K_{ij}=\langle W_iW_j\rangle$，$B_{ij}=\langle X_iX_j-W_iW_j\rangle$，$H_{ij}=\langle X_i W_i W_j\rangle$。对任意非负表 $c$ 及实 $a$ 有
$$
   \boxed{\qquad
     \left\langle e^{a(X_c-c^{\mathsf T}m)}\right\rangle
                 \le \exp\left(\tfrac12 a^2 c^{\mathsf T}Kc\right).
          \qquad}                                                   \tag{2}
$$
事实上对 $z_c=X_c+\mathrm i W_c$ 的 $\langle e^{x z_c+y\bar z_c}\rangle$，用[二元实稳定表示](product.md#二元行列式)的异号版本。非负表只是将源变量按 $c$ 的正倍数合并。多项式逼近分别有常数项一及表示
$$
 \det\begin{pmatrix}I+xR&xT\\-yT^{\mathsf T}&I+yS\end{pmatrix}.
$$
取 $x=y=a/2$，写为 $\det(I+J)$。则 $\operatorname{tr}J\to a c^{\mathsf T}m$，且
$$
       \|J\|_{\rm HS}^2=\tfrac14 a^2(
                \operatorname{tr} R^2+\operatorname{tr} S^2
                              +2\|T\|_{\rm HS}^2)
                    \longrightarrow a^2 c^{\mathsf T}K c .
$$
因为零点的两个纯二阶对数导数趋于 $\operatorname{Var}X_c-\langle W_c^2\rangle$，混合导数趋于 $\operatorname{Var}X_c+\langle W_c^2\rangle$。对每个复特征值用 $|1+w|^2\le\exp(2\Re w+|w|^2)$，再用特征值模平方和不超过 Hilbert–Schmidt 范数平方，得 (2)。

## 平均的同号荷下界

对每个 $j$ 且 $m_j>0$，有
$$
  \boxed{\quad
    \sum_i c_i\sqrt{B_{ij}(B_{ij}+2K_{ij})}
        \ge m_j\left(c^{\mathsf T}m
                    -\sqrt{2\log(1/m_j)\,c^{\mathsf T}Kc}\right).
       \quad}                                                       \tag{3}
$$
给定全部强平面外分量，条件圆周读数加横线。用[双角 Gram 式](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)中同奇偶的两组荷 $e_i+e_j,e_i-e_j$，Cauchy 给
$$
                    \bar m_i^2 \bar m_j^2
                    \le \bar B_{ij}(\bar B_{ij}+2\bar K_{ij}) .
$$
确实两个对角项读取和、差两种荷，交叉项读取 $e_i,e_j$ 的两个一阶均值。两边补上实际半径的相同次幂即可。取回平均，再按每个 $i$ 用 Cauchy，(3) 左端不小于 $\langle\bar m_j X_c\rangle$。此处 $\bar m_j$ 只读给定的平面外数据，$0\le\bar m_j\le1$。以 $\bar m_j/m_j$ 加权，相对熵至多 $\log(1/m_j)$，用 (2) 的负向试验即得 (3)。

## 一次谱分离

取
$$
        t=M u^8\delta,\quad p=h/t\le u^{10}\delta^{-2},\quad
        v_0=M^2\ell^{-4},\qquad r=M^2\ell^{-8}.
$$
充分小的 $u$ 下 $r\ge\sqrt p$。
沿用[逐点选尺度](coarse.md#按点选择尺度)，但把正则部分的平方和改用全矩阵谱迹。以下 $\ell^C$ 只表示固定次幂。可逐记录选取 $v_i\in[v_0,2]$，分成 $O(\ell)$ 档，使
$$
 \begin{aligned}
   V^{-1}\sum_i \mathbb E[v_i^2\mathbf1_{\{v_i>v_0\}}]
                &\le C p\ell^C+o_V(1),\\
   c^{\mathsf T}Kc
       &\le C v\left(\sum_i c_i\right)^2+C r^{-2}\sum_i c_i^2
                    &&(c\ge0,\ c_i=0\text{ 若 }v_i\ne v),\\
    K_{ij}&\le C\sqrt{v_i v_j}+|E_{ij}|,\qquad
        V^{-1}\mathbb E\sum_{ij}|E_{ij}|^2\le C\ell^C/r+o_V(1).
 \end{aligned}                                                       \tag{4}
$$
事实上取从 $v_0$ 到一的二进尺度 $v$，末档可取二。对每个 $v$，以 $a=v/\ell^2$ 作格频截断。高于等于 $a^2$ 的格 Laplace 谱投影记作 $P$，$Q=I-P$。把 $K^{1/2}$ 分为
$$
         K^{1/2}Q + K^{1/2}P J + K^{1/2}P(I-J)
                            = U_v+R_v ,
$$
其中 $J$ 为 $P K P$ 大于 $C'/a^2$ 的谱投影，$U_v$ 取前两项之和。用[投影和全矩阵谱估计](../anisotropy/spectral.md#结论)，本图的输入见[正常端点估计](sensitive.md#正常端点上去掉一次粗界)。中项总平方和的均值除以体积至多 $C p/a+o_V(1)$，末项满足 $\|R_v\|\le C/a$。首项每列的长度平方为 $QKQ$ 的对角，以外至多 $O(h^{20})+o_V(1)$ 的概率不超过 $v$，这里指每个固定位置的例外概率。确实无记录图上 $Q W$ 除常数外每点平方的次高斯尺度为 $C a$，常数列的二阶矩为 $M/(hV)$，再用条件 Jensen。取 $v_i$ 为 $U_v$ 第 $i$ 列长度平方至多 $4v$ 的第一档，末档令 $U_v=K^{1/2},R_v=0$。由前一档的估计和 Markov 不等式，得到 (4) 第一行。对 $K^{1/2}c$ 用三角不等式得第二行。

为说明最后一行，记 $G=K^{1/2}$。对每一对档位取
$$
              E^{vw}=R_v^*G+G^*R_w-R_v^*R_w .
$$
在指定两档的指标上用相应的 $E^{vw}$ 就给出 (4) 的逐项界。全矩阵 $K$ 在大于 $C/r^2$ 的谱上，谱迹均值除以体积至多 $Cr+o_V(1)$，在其余谱上平方迹的同样平均至多 $C/r+o_V(1)$，后一项由前一项对所有 $a\ge r$ 的版本求和得到。故 $G$ 在大谱部分与 $R_v$ 相乘，Hilbert–Schmidt 范数平方的平均至多 $C r/r^2+o_V(1)$。在低谱部分，注意 $R_v$ 自身也是 $G$ 右乘压缩，故两个低谱部分相乘的同一费用至多 $C/r+o_V(1)$，由 Schatten 的四次范数 Hölder 即得。两大谱部分也可只将一侧按谱迹算、另一侧用 $R_v$ 的算子范数。严格地说，均在 $G,R_v,R_w$ 的输出侧插入 $K$ 的两类谱投影，$R_v$ 在每类上的算子范数仍至多 $C/r$。对有限档求和，证得 (4)。

## 第一端点的下限及谱余项

置
$$
       x_0=M^3 u^{-2}\delta^4,\qquad
            P_0=p M^{-4}\ell .
$$
有 $x_0\le 4M\delta^4$、$t\ell\ll x_0^3$。照[两点强制](weaker.md#低频保留实际二次谐波)的记号，须估
$$
       \frac MV \mathbb E\left[t\sum_{i\notin S}D_i^{a_{ii}}
                      + h\sum_{i\ne j,\ i,j\notin S} R_{ij}^{a_{ij}}\right].
$$
简写 $x=m_i,\ y=m_j,\ H^*_{ij}=H_{ij}^{a_{ij}},\ R^*_{ij}=R_{ij}^{a_{ij}}$，$A_i^\circ=M_{ii}^{a_{ii}}$。

* 若 $x<x_0$，用[抽样上尾及异常行和](../anisotropy/modulus.md#两个抽样上尾)，该行按 $M$ 计费至多 $C M(x\ell+t\ell)$ 加可积余项。由[后验尾 (3)](weaker.md#二值探针下的谱估计)，这种端点的概率至多 $C P_0+o_V(1)$。总费用至多 $C M x_0\ell P_0+C h^5+o_V(1)\le C u^8\delta^2\ell^2+o_V(1)$。
* 其余 $i$ 上删去抽样上尾后可用 $b_i^{a_{ij}}\le C x$，$b_i^{a_{ii}}$ 同样。此处上尾指所引抽样估计的 $\epsilon_i>x_0$，用 $\mathbb E\epsilon_i^2\le C h^{20}$ 及同一行和至多支付 $O(h^5)$。对角的 $t D_i^{a_{ii}}$ 由 $M_{ii}^{a_{ii}}\ge c\max(x^4,t b_i^{a_{ii}})$ 至多 $C\min(t/x^2,x)$。在 $x\ge M/2$ 时付 $C t/M$，其余付 $C M t^{1/3}P_0+o_V(1)$。后一项除对数因子外是 $O(u^{38/3}M^{-8/3}\delta^{-2})$，由 $M\ge u^{8/5}$ 足够。
* 对非对角，由[标记不等式](sensitive.md#其余的对)相同的计算，
  $$
     M R^*_{ij}\le C\frac{M K_{ij}}{x^2},\quad
     M R^*_{ij}\le C\frac{M K_{ij}^2}{x y},\quad
     M R^*_{ij}\le C\frac{M x H^*_{ij}}{A_i^\circ y}H^*_{ij},
          \qquad h\sum_{j\notin S,j\ne i}H^*_{ij}\le C A_i^\circ.       \tag{5}
  $$
  其中 $t\le x^3$，$A_i^\circ\ge x^4$。若 $y<x_0^3$，用第一项按列求和，在 $h\sum_i K_{ij}=y$ 后每列至多 $C M x_0$，还要乘 $C P_0+o_V(1)$，故也已解决。

以下 $y\ge x_0^3$。保留满足 $K_{ij}\le C_1\sqrt{v_i v_j}$ 的项，取 $C_1$ 充分大，其余由 (4) 的余项付费。确实对其余有 $K_{ij}\le2|E_{ij}|$ 且 $K_{ij}\ge v_0$，故按 (5) 第一式总费用至多
$$
                C\ell^C\frac{h M}{x_0^2 v_0 r}+o_V(1)
             \le C\ell^C u^{22}M^{-8}\delta^{-9}+o_V(1).
$$
这仍在 (1) 许可范围内。

## 同一列上的两个检验

对固定 $j$ 将第一端按 $v_i=v$ 及 $x=m_i$ 的二进档分组，后者从 $x_0$ 开始，写 $x\asymp z$ 表示当前一档。令 $w=\sqrt v$，$w'=\sqrt{v_j}$。在每一组内只保留满足
$$
                   H_{ij}\le C_2\ell^{3/2} y(z+w)                   \tag{6}
$$
的项。由[整列估计 (1)](column.md#结论)，不满足的第一端点数目至多 $C/(r^2(z+w)^2)$。确实在这些点上取指示表为 $c$，按 (4) 第二行，若点数为 $n>0$，则
$$
      C_2 n \ell^{3/2} y(z+w)
             \le C\ell^{3/2} y[n(z+w)+\sqrt n/r] .
$$
选充分大 $C_2$ 即得。还有 $H_{ij}\le 2m_i K_{ij}\le C z w w'$，故出现例外时 $y\le C w'$。

对 $M/2\le x\le 3M/2$ 且 $v_i=v_0$ 的第一端再检验
$$
                \sqrt{B_{ij}(B_{ij}+2K_{ij})}\ge c_0 M y             \tag{7}
$$
其中 $c_0$ 充分小。例外的数目至多 $C\ell/(r^2 M^2)$。由 (3)，再次取例外点的指示表，有
$$
           c_0 M n\ge M n/2-
                     C\sqrt\ell\,[\sqrt{v_0}n+\sqrt n/r] .
$$
$\sqrt{\ell v_0}=o(M)$，给出所称上界。又 $B_{ij}\ge x y-2K_{ij}$，所以出现这类例外也须 $y\le C w'$。

两种例外均由 (5) 第一式、$K_{ij}\le C w w'$ 计费。每一列上的费用至多
$$
                  C\ell^C\,\frac{h M}{r^2 x_0^2 M}\,w'
                         \mathbf1_{\{y\le C w'\}} ,
$$
因为 $w/(z+w)^2\le1/w\le\ell^2/M$。平均列后有
$$
      V^{-1}\sum_j\mathbb E[w'\mathbf1_{\{y\le C w'\}}]
                          \le C\ell^C p/M^3+o_V(1).
$$
对 $w'=\sqrt{v_0}$ 用 $y<M/2$ 的概率。对 $w'>\sqrt{v_0}$ 用 (4) 第一行及 $w'\le (w')^4/v_0^{3/2}$。合起来至多支付
$$
        C\ell^C h p/(r^2 x_0^2 M^3)+o_V(1)
                     \le C\ell^C u^{32} M^{-12}\delta^{-11}+o_V(1),
$$
这里用了 $h\le M u^{18}/\delta$，$p\le u^{10}/\delta^2$。也可用 $h/r^2\le t$ 将费用写成 $C\ell^C u^{22}M^{-8}\delta^{-9}$。

所有保留项都可在 (6) 中换用 $H^*_{ij}$，只须丢掉可积的抽样尾。因为[抽样上尾](../anisotropy/modulus.md#两个抽样上尾)给 $H^*_{ij}\le C H_{ij}+C t K_{ij}(\ell+\delta_{ij})$，$h V^{-1}\sum\mathbb E K_{ij}\delta_{ij}\le C h^{10}$，且 $t\ell\le y$。在 $t K_{ij}\delta_{ij}$ 大于其余上界时，用 $M_{ij}^{a_{ij}}\ge t H^*_{ij}$，故这些项总共只付 $O(h^{10})$。

## 合计

当第一端点不符合 (7) 的检验前提，即 $x$ 不在正常区间或 $v_i>v_0$，用 (5) 第三式及 (6) 的 $H^*$ 版，整行只付
$$
                         C\ell^{3/2} M x(x+\sqrt{v_i}).
$$
按点平均，$x$ 异常时的 $x^2$ 费用至多 $C\ell^C p/M^2+o_V(1)$，只须对[后验尾 (3)](weaker.md#二值探针下的谱估计)的 $C p\ell/l^4$ 上尾积分。$v_i>v_0$ 时的 $v_i$ 均值也至多 $C\ell^C p/M^2+o_V(1)$。交叉项用 $2x\sqrt{v_i}\le x^2+v_i$，另一项在正常范围时乘异常概率即可。因此总费用至多 $C\ell^C p/M+o_V(1)$。

其余第一端 $x\asymp M$ 且 $v_i=v_0$。若 $M/2\le y\le3M/2$ 且 $K_{ij}\le M^2/16$，直接用[正常端点估计 (5)](sensitive.md#正常端点上去掉一次粗界)，取 $\kappa=1/2$。在该文 (3) 取 $r'=u^{4+1/6}$，有 $\mathbb E A_i^2\le C u^{6+1/6}\delta^{-2}+o_V(1)$，于是这批项的总费用也在 (1) 内。

最后一批中，要么 $y$ 异常，要么 $K_{ij}>M^2/16$ 从而 $w'\ge c M$。此时 (7) 给
$$
                    M_{ij}^{a_{ij}}\ge B_{ij}
                            \ge c\frac{M^2 y^2}{M y+K_{ij}} .
$$
又由 (6) 和直接估计有 $H^*_{ij}\le C\ell^{3/2} M\min(K_{ij},y)$。故当 $K_{ij}\ge M y$ 时 $M R^*_{ij}\le C\ell^3 M K_{ij}$；当 $K_{ij}<M y$ 时 $M R^*_{ij}\le C M^2 K_{ij}^2/y$。每列按 $h$ 加总，第一种只需注意存在该项时 $y\le C w'$，第二种用 $K_{ij}\le C M w'$，所以总费用至多
$$
                  C\ell^3 M^2 w'\mathbf1_{\{|y-M|>M/2\ \text{或}\ w'\ge c M\}} .
$$
用上一节相同计算，平均后至多 $C\ell^C p/M+o_V(1)$。由 $M\ge u^{8/5}$，各项相加给出 (1)。
