# 临界原格的一位纵列和一次平移

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$。本节不先取任何场极限，不用二点的相对位置幂、柱曲率或正边界。在一只固定倒像盒中，每行只读一根实轴的一位。使用实际的单步差分，以两侧同一二值试验的一个方向的概率差，定量控制全体积窗的一阶特殊共形响应。格点误差在二进尺度上绝对可和。

## 单表几何

取任意固定 $0<\delta<3/2$。记
$$
  G(x)=E(s_0\cdot s_x),\quad X_R=\sum_{|x|_\infty\le R}G(x),\quad
  a_R=(X_R/R^3)^{1/2},\quad
  \Phi_R(g)=\frac1{R^3 a_R}\sum_i g(i/R)\cdot s_i .
$$
$R$ 可为任意大正实数。$I z=z/|z|^2$。在参数盒 $D=(1,5)\times(-2,2)^2$ 上记 $z=(u,v,w)$，$e=e_2$。用网格数
$$
    M=2\left\lceil R\log^2(2R)/\sqrt{X_R}\right\rceil,\qquad
    N=\lfloor cR\rfloor,\qquad h_R=4/N .
$$
三个方向依次分成 $M,N,M$ 个等长格，中心集为 $\Lambda_R$，格体积 $v_R=64/(M^2N)$。在 $i(z)$ 取距 $R I z$ 最近的格点，关于第二坐标反射对称地取整。下文 $c>0$ 固定充分小，取整后各点互异。镜像表用第一坐标反号，记为 $\vartheta$，在另一侧严格取镜像格点。相邻 $v$ 格的物理格点位移为 $O(1)$。

在每侧先取一个独立均匀转角 $\theta$。第一格号交替取 $\sigma(z)=1,2$，沿整条 $v$ 列及第三格号不变。条件于场和转角，独立取一位 $\eta_z=\pm1$，其均值为 $(\mathcal R_\theta s_{i(z)})_{\sigma(z)}$。另一侧用自己的同一规则。真实表使用的格点数每侧为
$$
          M^2N\asymp\frac{R^3}{X_R}\log^4(2R)
                              \le C R^2\log^4(2R).                  \tag{1}
$$

对实双分量测试 $f$，在盒外延为零，读
$$
    T_R(f,h)=\frac{2v_R}{a_R}
                 \sum_{z\in\Lambda_R}
                 |z|^{-2\delta} f_{\sigma(z)}(z-he)\eta_z .
$$
固定一批格点和转角，比较 $h=0,h_R$。只平移测试的列权一格，格点上的 $|z|^{-2\delta}$ 不移。用 $T'_R$ 表另一侧。对 $\lambda=\pm1$ 定义两侧独立抛币同时成功的概率
$$
    P_R(f,\lambda;h)=\frac14 E\left[
        (1+\lambda\cos T_R(f,h))(1+\lambda\cos T'_R(f,h))\right].
$$
取一项非负实数
$$
 \boxed{\quad
   d_R=\sup_{\substack{f\in C_c^\infty(D;\mathbb R^2),\
                    \|f\|_{C^2}\le1\\ \lambda=\pm1}}
              \frac{P_R(f,\lambda;h_R)-P_R(f,\lambda;0)}{h_R}.
 \quad}                                                             \tag{2}
$$
可只取可数稠密集，$f=0$ 给零。以下给 $d_R\le C$ 及其对反演的实际作用。

## 均方恢复体磁窗

写 $g_f(y)=|y|^{2\delta-6} f(I y)$。用 $\Phi_R^{(\theta)}$ 表把场整体转过本侧同一角度后的磁窗。则
$$
 \boxed{\quad
       \|T_R(f,0)-\Phi_R^{(\theta)}(g_f)\|_2
                           \le C \log^{-2}(2R)\,\|f\|_{C^1}.
       \quad}                                                       \tag{3}
$$
这一步同时用于 $f$ 和 $\partial_v f$。盒的体积常数和每个交替轴的系数二都计在表内。

由[临界两尺度界](../../infrared/scale.md#结论与临界点)及[普通二点的严格上幂](../../large-charge/magneticpower.md#结论)，有固定 $0<\epsilon<1/2$ 使
$$
      c_0 R\le X_R\le C R^{2-\epsilon},\qquad
               G(x)\le C(1+|x|)^{-1-\epsilon}.
$$
特别 $M\to\infty,\ M=o(R)$，$m_0=R/M\asymp\sqrt{X_R}/\log^2(2R)$。由反演在此盒双 Lipschitz 可选所述 $c$。私有一位噪声，即减去给定场和转角的条件均值，方差至多 $C v_R a_R^{-2}\|f\|_\infty^2$，按 (1) 已够。

把第一格号的相邻两格并成一格，对每个颜色用本色样本代表整个合并格。条件均值就是对 $D$ 作积分，每个位置的权和自旋均取其代表点。先把权恢复为 $|z|^{-2\delta} f(z)$，再把两轴各自的代表自旋恢复成同一 $[R I z]$ 格点的自旋。前一误差的权上界为 $C\|f\|_{C^1}/M$。后一误差的格点移动量为 $O(m_0)$。以下按固定旋转后的两个坐标分别估计。

设 $\mu$ 为任一色代表点的质量表，每点质量 $2v_R$，或将盒内 Lebesgue 测度按 $[R I z]$ 推前的表。对任意格点 $x$ 和 $1\le l\le C_1R$，有
$$
       a_R^{-2}\sum_{|y-x|\le l}\mu(y)G(x-y)
         \le C\left(\log^{-4}(2R)+X_{C_2 l}/X_R\right).             \tag{4}
$$
范数取最大范数。对稀疏表，半径 $j$ 的格盒内点数至多 $C j(1+j/m_0)^2$。记 $g(j)=G(je_1)$，则壳贡献按二幂 $j$ 求和时只须估计
$$
       C v_R a_R^{-2}\left(
          1+\sum_{j\le 2l} j\,g(\lfloor j/2\rfloor)
              + m_0^{-2}\sum_{j\le 2l} j^3 g(\lfloor j/2\rfloor)\right).
$$
第一和由严格上幂可和。第二和由[轴向两侧比较](../../infrared/scale.md#自由态与两个方向的反射)至多为 $C X_{C_2l}$，对各档取轴距的固定小倍壳作下界即可。$v_R m_0^{-2}\asymp R^{-3}$。稠密表每点质量至多 $C R^{-3}$，也得 (4)。取 $l\asymp R$ 时由固定倍率增长得共同常数，足够处理权的恢复。

为控制移动自旋的误差，取充分小的 $\xi>0$，令 $L=\sqrt{X_R} R^\xi$。则 $L=o(R)$，且
$$
        X_{C_2 L}/X_R\le C X_R^{-\epsilon/2} R^{\xi(2-\epsilon)}
                                      \le C R^{-\epsilon/4}.
$$
在均方根的平方展开中，$R|I z-I z'|\le 2L$ 的部分用 (4)，对每个近对的四项分别估计即可。余下部分的每个二点差由[分离格点的一步导数](../../ward/flux/chart.md#结论)望远镜给出。若初始距离在 $[j,2j]$，改动不超过 $C m_0$，差至多
$$
                       C(m_0/j)X_j/j^3 .
$$
这里 $j\ge L$，整个段仍有可比距离。每一档在参数盒中的质量至多 $C (j/R)^3$。乘 $a_R^{-2}$ 后求和，远部至多 $C\sum_{j\ge L}(m_0/j) X_j/X_R\le C m_0/L$，和只取到 $C_1R$ 的二幂。最后对 $y=I z$ 换元，得到 $g_f$。在格胞上以中心权代替平滑权的均方根费用为 $O(R^{-1}\|f\|_{C^1})$，仍由 (4) 即得。这证明 (3)。

## 从单方向概率到体积响应

取 $D_0=(5/4,9/2)\times(-3/2,3/2)^2$。对 $f$ 支在 $D_0$，定义 $f^\sharp(z)=f(M_2 z-h_R e)$，$M_2$ 为参数第二坐标反号。对充分大 $R$ 它支在 $D$，有相同的 $C^2$ 范数。由原格反射，两个端的同时实验中，$f^\sharp$ 在 $0,h_R$ 的读数分别有 $f$ 在 $h_R,0$ 的律。因而 (2) 同时上盖原来差的绝对值。再用
$$
            P_R(f,1;h)-P_R(f,-1;h)=E\cos T_R(f,h)
$$
即可逐格比较本侧探针。

对 $j=0,1,2$，当 $|h|\le h_R$ 时 $\|\partial_h^j T_R(f,h)\|_2\le C\|f\|_{C^2}$，直接按 (4) 及私有噪声估计。故对全体 $D$ 上的测试都有 $d_R\le C$。对 $D_0$ 内的测试，用二阶导数把差商换到零点导数，付 $O(R^{-1})$。再用 (3) 及其对 $\partial_v f$ 的版本，利用 $\sin$ 有界且为 Lipschitz 函数，得到
$$
 \boxed{\quad
  \left|\left.\partial_h E\cos\Phi_R(g_{f(\cdot-he)})\right|_{h=0}\right|
           \le C\big(d_R+\log^{-2}(2R)\big),\quad
               \|f\|_{C^2}\le1,\quad \operatorname{supp}f\subset D_0 .
    \quad}                                                         \tag{5}
$$
撤去整体转角用了内部旋转不变性。由 $I(I y+h e)=g_{-he}(y)$，这里的 $g_{-he}$ 表示特殊共形映射，(5) 正是体窗的无穷小特殊共形响应，维数取 $\delta$，方向取 $-e$。所有常数可在 $0<\delta<3/2$ 的紧子区间一致选取。

估计 (5) 没有除以格距放大 (3) 的误差。原因是实际试验在同一批格点上只移动权，导数再次是相同类型的恢复。下文的[全列应用](summation.md)只在二进 $R$ 上使用此估计。
