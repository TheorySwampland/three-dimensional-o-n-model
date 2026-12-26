# 同一小容量掩膜上的一次能量

**研究推导，待复核。** 采用[整球测试](prior.md)与[两套坐标](obstacle.md)的三维 $\beta_\chi$ 零场自由 XY 伸缩协变磁场极限。分量二点为 $\delta_{ij}|x-y|^{-q}$，$1<q=2\Delta<2$，无接触。各边取一个局域空间向量
$$
     U(x)=\mathcal A_x(\Psi_x),\qquad \Psi_x=s^\Delta\Phi(x+s\,\cdot).
$$
模板及其至二阶的参数导数有统一上界和支撑，固定参数时关于空间正交群按向量变换。两边模板可以不同，用固定的光滑双 Lipschitz 变换 $y=g(x)$ 配对。各边各有一份样本，不要求独立。写
$$
      0<\kappa\le c_0,\qquad p=\kappa/s,\qquad d=1/p,\qquad
                m=\lceil\log_2(3+\log(1/s))\rceil.
$$
先固定 $\kappa$，再令 $s\downarrow0$。以下常数可统一取到小 $\kappa$。

## 结论

预先可取对数大小 $O(s^{-19/20}\log(1/s))$ 的确定有限掩膜族，$0\le b\le1$，两边同标号时 $b^{(0)}(x)=b^{(1)}(g(x))$。每份终值掩膜在各自坐标都满足
$$
 \int(1-b)\le C\kappa,\qquad
 \|\nabla b\|_2\le C\sqrt\kappa,\qquad
 \|bf\|_{H^1}\le C\|f\|_{H^1}.                                     \tag{1}
$$
每边单独去掉概率至多 $C e^{-c p}$ 的事件后，任意一对保留样本都可选同一标号，使两边同时有
$$
                 \boxed{\quad
                 \|b U\|_{H^{-1}}\le C s/\sqrt\kappa .
                 \quad}                                            \tag{2}
$$
终值掩膜是两因子之积，每个因子在本边或另边坐标中可写成 $1-G*\sigma$，$G(x)=e^{-|x|}/(4\pi |x|)$，$\sigma$ 是总变差至多 $C\kappa$ 的有号测度。这个表示用于[法向积分](rough.md#掩膜在一张面上的变化)及空间平滑。

关键是在同一对势上取一串截断高度。用分段指数对整串高度同时作对偶，得到一个共同的乘法矩阵。把有限势网中这类矩阵的凸组合反馈给势，Brouwer 不动点使所有用到的截断都靠近同一个障碍。因而不需要把 $m$ 份小容量代价加起来。

## 截断族

在每套坐标内固定一只大立方体 $D$，使 $U$ 的支撑与外部相距至少一。记 $H=1-\Delta_x$。对所有
$$
   0\le\zeta=G*\mu\le1,\qquad
   \mu\ge0,\qquad \operatorname{supp}\mu\subset\overline D,\qquad
                            \mu(\mathbb R^3)\le C_0\kappa             \tag{3}
$$
取[正势网](obstacle.md#压到预先给定的有限族)，精度 $C s^{19/30}$，代表仍满足 (3)。$C_0$ 最后确定。两边的网作直积，用 $j=1,\ldots,J$ 标号，代表记作 $\widetilde\zeta_j^{(i)}$，$i=0,1$。定义
$$
  n_h=1+m-h,\quad \delta_h=c_1 n_h^{-2},\qquad
  \theta_m=1/16,\quad
  \theta_h=\theta_{h+1}+\delta_{h+1}+2\delta_h,\quad 0\le h<m .
$$
取 $c_1$ 充分小使全部 $\theta_h+\delta_h<1/8$。记
$$
    \chi_h(u)=1-\frac{\min(u,\theta_h+\delta_h)-\min(u,\theta_h)}
                         {\delta_h}\qquad(0\le u\le1).
$$
以两边对应的 $\chi_h(\widetilde\zeta_j^{(i)})$ 相乘，按 $g$ 换元，得两套相容的 $b_{j,h}$。最后只用 $h=m$。由[正势的乘法 (3)](obstacle.md#一个正势的乘法)，
$$
 \int(1-b_{j,h})\le C_*\kappa,\qquad
 \|\nabla b_{j,h}\|_2\le C_* n_h^2\sqrt\kappa,\qquad
 \|b_{j,h} f\|_{H^1}\le C n_h^2\|f\|_{H^1}.                        \tag{4}
$$
$C_*$ 可依赖 $C_0$，最后一项的 $C$ 与 $C_0$ 无关。终值的有号测度表示由[凹截断的正势表示](obstacle.md#单因子的另一种表示)和上式中两个 $\min$ 相减得到。

## 所有截断高度共用一个矩阵

只写一边。固定 $j$，在本节省略该下标，记 $Y_h=b_h U$，$E_h=\|Y_h\|_{H^{-1}}$。除去概率至多 $C e^{-cp}$ 的事件，对每个 $j$ 存在一个实 $3\times3$ 矩阵 $W_j$，使
$$
 \begin{aligned}
  &\|W_j\|_{H^1}\le C\sqrt\kappa,\qquad
        Y_h=W_jY_h+R_{j,h},\\
  &\|R_{j,h}\|_{H^{-1}}\le C_* n_h^3
                          (\sqrt{s E_h}+s/\sqrt\kappa)
                \qquad (0\le h\le m).                              \tag{5}
 \end{aligned}
$$
矩阵范数是各项的平方和开根，首式的 $C$ 与 $C_0$ 无关。

给定一族实测试 $f_h\in H^1$，对每个输出分量 $i$ 作[两份分段平均](prior.md#两份分段平均)，用同一法向、起点和段长 $d$。各张面的量先相加成 $B=\sum_h B^{h}_{f_h}$，然后定义 $\mathcal L=\iint B$ 和 $Q=\iint B^2$。在每个高度段，所有切向权和模板合在一起仍是同一个镜奇板读数的法向平移。[分段法向指数](interval.md#一个分段指数)只数段数，所以
$$
                    E e^{\mathcal L-C s Q}\le e^{C p} .
$$
各读数在同一张面上的系数总量可以任意大，等比例放大法向指数的实参数即可。用[小尺度估计及分段误差](prior.md#小尺度的误差)得
$$
 \begin{aligned}
  |\mathcal L-\sum_h\textstyle\int f_h Y_{h,i}|
        &\le C_*\sum_h n_h^2\sqrt{s d}\,\|f_h\|_{H^1},\\
  \sqrt Q&\le C\|\sum_h f_h Y_h\|_{H^{-1}}
                             +C_*\sum_h n_h^2 d\,\|f_h\|_{H^1}.
 \end{aligned}                                                       \tag{6}
$$
确实该文的小尺度好事件只用未遮去的 $U$，其中 $Cs\le d$ 可由 $c_0$ 足够小保证。热核交换误差至多 $C_* n_h^2 d^2\sqrt\kappa$，线性项的掩膜位移费 $C_* n_h^2d\sqrt\kappa$，平方项的开根用 (4)。其余 $d^2$ 项在固定 $\kappa$ 时合并到 $\sqrt{s d}$ 中。这里第二行在求三角上界前，保留所有未分段的 $f_h Y_h$ 的和。故主项常数独立于 (4)。

[先验迹](prior.md#先验迹)对第 $h$ 个分量的对角块给 $T_h\le C_*(E_h+n_h^4 d^2)$。取所有 $H^1$ 分量的同一有限维截断，各分量使用独立的高斯先验，方差在二进网中取
$$
                 \tau_h^2\asymp
          \frac{p}{C_* n_h^2 s (E_h+n_h^4 d^2)} .
$$
网的每个分量只需 $O(1+\log(1/s))$ 个候选，连同 $j$ 在内的对数计数为 $o(p)$。由[高斯平移](prior.md#同时选取全部测试)，在取并后的同一好事件上，
$$
       \mathcal L\le C p+C s Q
            +C s\sum_h\tau_h^2 T_h+\sum_h\frac{\|f_h\|_{H^1}^2}{2\tau_h^2}.
$$
交叉迹项因先验独立消失。放大到全迹后取递减事件极限，如前引证明。这里 $s\sum_h\tau_h^2 T_h\le C p$，常数可取与 $C_0$ 无关。全体测试同乘任意实数后优化，配 (6) 得
$$
  \left|\sum_h\int f_h Y_{h,i}\right|
      \le C\sqrt\kappa\,\left\|\sum_h f_h Y_h\right\|_{H^{-1}}
             + C_*\sum_h n_h^3(\sqrt{s E_h}+s/\sqrt\kappa)\|f_h\|_{H^1}.
$$
对 $((\sum_h f_hY_h),(f_h)_h)$ 的像作一次 Hahn–Banach 延拓，得到 (5) 的一行，三个输出合并即得。

## 随权连续的障碍

现固定两边的好样本及各自所有 $W_j$。在概率单纯形 $\lambda=(\lambda_j)_{j\le J}$ 上，分别在两边定义
$$
 \begin{aligned}
   w &= \sum_j\lambda_j |W_j|,\\
   \rho_j&=|\nabla W_j|^2+|W_j|^2+
               \sum_{h=0}^m n_h^{-6}|W_j|^2|\nabla b_{j,h}|^2,\\
   \rho&=\sum_j(\lambda_j+1/J)\rho_j,\qquad V=G*\rho .
 \end{aligned}
$$
由 (4) 最后一项，$\int |W_j|^2|\nabla b_{j,h}|^2\le C n_h^4\|W_j\|_{H^1}^2$。故有
$$
                     \|w\|_{H^1}^2+\int\rho\le C\kappa              \tag{7}
$$
且常数独立于 $C_0$。加入 $1/J$ 用来避免势的某个系数退到零。

记 $[u]_0^1=\max(0,\min(1,u))$。取固定光滑紧支截断 $0\le\chi\le1$，在 $U$ 支撑的一圈邻域为一，支于 $D$ 内。令
$$
      f_\lambda=\chi\max\{[8 w-1]_0^1,[2 V-1]_0^1\}.
$$
$H^1$ 范数至多 $C\sqrt\kappa$，用[正势截断 (4)](obstacle.md#一个正势的乘法)。$\lambda\mapsto f_\lambda$ 在 $H^1$ 中连续。确实令 $V_j=G*\rho_j$，$V\le1$ 时每个 $V_j\le J$，故可在第二个截断中把每个 $V_j$ 预先换成 $\min(V_j,J)$，结果不变。替换后它们都属 $H^1$，用有限线性组合和 $H^1$ 中正部的连续性即可。

令 $\zeta_\lambda$ 为所有 $H^1$ 中几乎处处大于等于 $f_\lambda$ 的最小范数元，即 $f_\lambda$ 加上 $-f_\lambda$ 到非负锥的正交投影。它连续依赖 $\lambda$，并且 $0\le\zeta_\lambda\le1$，$H\zeta_\lambda\ge0$，后者由非负方向变分。支撑 $D$ 外 $f_\lambda=0$，在此对最小元作任意紧支变分后再取正部，范数只能进一步减小，故 $H\zeta_\lambda$ 支于 $\overline D$。

还须保证质量只有 $O(\kappa)$。置 $B=\{f_\lambda>0\}$，由 $[8w]_0^1+[2V]_0^1$ 可行及 (7)，满足 $\xi\ge1$ 于 $B$ 的最小范数元 $\xi$ 有 $\|\xi\|_{H^1}^2\le C\kappa$。由[集合障碍 (6)](obstacle.md#一次更新)，$\int\xi=\int H\xi\le C\kappa$。有 $\zeta_\lambda\le\xi$，因为两者的最小、最大值分别在两个问题中可行，范数平方和不变，再用唯一性。故
$$
             \int H\zeta_\lambda=\int\zeta_\lambda\le C\kappa .
$$
第一等号用逐渐放大的光滑截断及 $\zeta_\lambda\in L^1$。于是 $\zeta_\lambda$ 在两边均满足 (3)，只须从开始取足够大的绝对 $C_0$，它与用该网得到的余项常数 $C_*$ 无关。

## 不动点与反复开平方

在两边势的 $L^2$ 直和内，记 $(\zeta_\lambda^{(0)},\zeta_\lambda^{(1)})$ 到第 $j$ 个代表对的距离为 $d_j(\lambda)$，网精度为 $\epsilon=C s^{19/30}$。把 $(2\epsilon-d_j(\lambda))_+$ 归一为和一，即得单纯形连续自映射。取 Brouwer 不动点 $\lambda$。每个活跃标号 $j$，即 $\lambda_j>0$，两边都有
$$
                  \|\widetilde\zeta_j-\zeta_\lambda\|_2
                                                 \le 2\epsilon .
$$
下文只用这些标号。在任一套坐标中写
$$
    A_h=\sum_j\lambda_j b_{j,h} W_j,\qquad
              \bar b_h=\sum_j\lambda_j b_{j,h}.
$$
有 $|A_h|\le w$，$|\nabla A_h|^2\le C n_h^6\rho$。这是在乘过掩膜之后才平均矩阵，使不同标号之间的差只需乘有界向量 $U$。由 (5) 得精确式
$$
        (I-A_h)U=\sum_j\lambda_j R_{j,h}+(1-\bar b_h)U .             \tag{8}
$$

令 $\eta=[2(1-\zeta_\lambda)]_0^1$。在 $\chi=1$ 且 $\eta>0$ 处有 $w\le1/4$ 和 $V\le1$。如[逆矩阵乘法 (7)](obstacle.md#一次更新)，在 $U$ 的支撑附近，$\eta\Gamma(A_h)$ 是 $H^1$ 乘子，范数至多 $C n_h^3$，$\Gamma$ 为 $(I-A_h)^{-1}$ 在 $|A_h|\le1/4$ 外的有界光滑延拓。对 $\nabla A_h$ 项使用 $\int_{\{V\le1\}}f^2\rho\le C\|f\|_{H^1}^2$。整个乘子可再乘一个支于 $\{\chi=1\}$ 内部的固定光滑截断。

对任一活跃 $j$ 和 $h<m$，将 (8) 乘以 $b_{j,h+1}\eta\Gamma(A_h)$。左端与 $b_{j,h+1}U$ 的差只在体积 $\le C\epsilon^2$ 的区域出现，因为 $\eta\ne1$ 蕴含 $\zeta_\lambda>1/2$，当边的代表若仍留权就须小于 $1/8$。右端最后一项按每个活跃 $j'$ 分开，
$$
     |\{ b_{j,h+1}>0,\ b_{j',h}<1\}|
                         \le C\delta_h^{-2}\epsilon^2 .
$$
这是因为在至少一套坐标内两枚代表相差至少 $\delta_h$，再用双 Lipschitz 性。各项点态都有统一界，$L^{6/5}\to H^{-1}$ 的费用至多 $C n_h^4 s^{19/18}$，按凸组合相加不损失标号数。

设 $E_h^*$ 为两边及全部活跃标号的第 $h$ 级最大能量范数，结合 (4)、(5) 得
$$
       E_{h+1}^*\le C n_h^8(\sqrt{s E_h^*}+s/\sqrt\kappa).
$$
所以令 $a_h=\max(1,\sqrt\kappa E_h^*/s)$ 后有 $a_{h+1}\le C n_h^8\sqrt{a_h}$。取对数逐次代入，因 $2^{-m}\log a_0=O(1)$ 且 $\sum_{l\ge1}2^{-l}\log(1+l)<\infty$，终值 $a_m$ 有统一上界。取任一活跃标号，证明 (1)、(2)。样本空间上只须检验有限族中是否存在能用的标号，完全不要求对偶矩阵或不动点有可测选择。
