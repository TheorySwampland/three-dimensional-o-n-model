# 两方向弱报告后的最坏磁化响应

**有限图定理，研究推导待复核。** 有限零场自由铁磁 XY，或这类图在有限读数上的弱极限。两个响应方向均可看过全部报告再选。下面在真实匹配试验中直接求这个算子范数在零精度处的右导数。

## 试验与界

令 $s_i=(X_i,Y_i)$，$V_{ij}=E[X_i X_j]$，取端点 $a,b$，$c=V_{ab}>0$。各点给出确定矩阵 $B_i$，$Q_i=B_i^{\mathsf T}B_i\preceq I_2$，权 $w_i\ge0$ 支在有限表上。读取
$$
             y_i=\sqrt t\, w_i B_i s_i+\xi_i ,
$$
噪声为独立标准实高斯向量，$C_t=\operatorname{Cov}(s_a,s_b\mid y)$。以下只用一个上界 $H\ge1$，
$$
 A_{ij}=w_i V_{ij}w_j,\qquad
 r_x^2=\sum_i w_i^2 V_{xi}^2,\qquad
              \|A\|_{\rm HS}+r_a r_b/c\le H .                       \tag{1}
$$
置
$$
 W_{ab|ij}=E[X_a X_b Y_i Y_j],\qquad
 d_{ab|ij}=V_{ab}V_{ij}-W_{ab|ij},\qquad
 S_{ij}=\tfrac12(d_{ai|bj}+d_{aj|bi}).
$$
定义 $m_i=V_{ai}V_{bi}$ 和 $l_i=W_{ai|bi}$，有
$$
       d_{ab|ii}=l_i,\qquad S_{ii}=m_i-l_i,\qquad S\succeq0 .
$$
第一式用 $X_i^2+Y_i^2=1$ 及[四腿的配对分解](../../continuity/cut.md)，半正定性用同文 (1)。各 $d,W$ 逐项非负，见[两色比较](../../os/cluster.md#分量不等式)。

在纯标准高斯 $y_i$ 下置 $z_i=B_i^{\mathsf T}y_i$，定义二阶实半正定矩阵
$$
          M=\sum_i w_i^2 l_i Q_i
                       +\sum_{ij}w_i w_j S_{ij} z_i z_j^{\mathsf T},
         \qquad \kappa=c^{-1}E_\gamma\lambda_{\min}(M).
                                                                    \tag{2}
$$
对每个固定 $1\le p<\infty$，有
$$
 \boxed{\qquad
       \left(E\|C_t/c\|_{\rm op}^{p}\right)^{1/p}
                  =1-t\kappa+O_{H,p}(t^2),\qquad
                    0\le t\le t_0(H,p).
       \qquad}                                                      \tag{3}
$$
左端用真实报告律。若用纯噪声输入，或输入密度相对纯噪声满足 $\|f_t-1\|_2\le Kt$，(3) 仍成立，余项可依赖 $K$。允许把不同顶点的报告行数取得任意大。

## 化为两点比和方向的夹角

令 $\mu_i=w_i^2 m_i/c$，略去零权，$R_i=V_{ai}/V_{bi}$，$Q:Q'=\operatorname{tr}(QQ')$。有
$$
 \boxed{\quad
  \kappa\ \ge\ \frac{c_0}{H}
       \sum_{i,j}\mu_i\mu_j
       \big(1-e^{-|\log R_i-\log R_j|}\big)
       \big(\operatorname{tr} Q_i\operatorname{tr} Q_j-Q_i:Q_j\big)
       \quad}                                                       \tag{4}
$$
其中 $c_0>0$ 绝对。末因子在 $Q_i,Q_j$ 是秩一正交投影时为两轴夹角的正弦平方。

先用[差向交换 (3)](../../large-charge/dipole.md#输入和交换)，对 $x_i=e^{\mathrm i\theta_i}$ 有
$$
 E[x_i x_j\bar x_a\bar x_b]
           \ge 4|V_{ai}V_{bj}-V_{aj}V_{bi}|.
$$
确实对两荷表 $i-a,j-b$ 从 $i$ 交换，去 $a$ 给四点，去 $j$ 给交错乘积，再对换 $a,b$。左边按两实色配对等于 $4(W_{ai|bj}+W_{aj|bi})$。所以
$$
  0\le S_{ij}\le\min(V_{ai}V_{bj},V_{aj}V_{bi}),\qquad
        S_{ij}^2\le m_i m_j e^{-|\log R_i-\log R_j|}.              \tag{5}
$$
零权项也可直接用前一不等式。对表
$D=E_\gamma M=\sum_i w_i^2 m_i Q_i$ 有 $\operatorname{tr}D\le 2cH$。

写 $[Q,Q']=\operatorname{tr} Q\operatorname{tr} Q'-Q:Q'$。高斯二阶及四阶公式给
$$
      E_\gamma\det M
         =\tfrac12\sum_{i,j} w_i^2w_j^2
                       (m_i m_j-S_{ij}^2)[Q_i,Q_j].                 \tag{6}
$$
具体地，$\det M=[M,M]/2$。二次项各自内部配对及确定项给 $\det D$。两种交叉配对中，写行列式为两枚反对称张量与两张矩阵的收缩，则使两个行指标共用一个 $Q_i$ 的收缩为零，另一种给 $-[Q_i,Q_j]$。这也覆盖 $i=j$。由于 $M\succeq0$，行列式是若干至多二次多项式的平方和，取 $M$ 的 Gram 表后用 Cauchy–Binet 即得。高斯超收缩及三角不等式给 $\|\det M\|_2\le 9 E_\gamma\det M$。再用
$$
 E_\gamma\sqrt{\det M}\ge c_1\sqrt{E_\gamma\det M},
 \qquad
 E_\gamma\sqrt{\det M}\le
            \sqrt{E_\gamma\lambda_{\min}(M)\operatorname{tr}D}
$$
即得 (4)。首式可直接对 $\det M$ 作 Paley–Zygmund。另有
$\kappa\le\lambda_{\min}(D)/c$，故只读固定同一轴时一阶折扣为零。

## 原格余项不付格点数

令 $P_t$ 为实际数据对纯噪声 $\gamma$ 的密度。记 $N_a,N_b,F$ 为在
$$
   P_t(y)=E_s\exp\left(\sqrt t\,\sum_i w_i z_i\cdot s_i
                     -\tfrac t2\sum_i w_i^2 s_i^{\mathsf T}Q_i s_i\right)
$$
内分别插入 $s_a,s_b,s_a s_b^{\mathsf T}$。对任一固定 $k\ge2$，下述余项在 $L^k(\gamma)$ 中成立，半径及常数可依赖 $H,k$。写 $U_i=w_iB_i s_i$，以 $\mathcal H_n(y)$ 表标准噪声的 Hermite 张量。插入 $T$ 后的 $t^{n/2}$ 系数是
$$
            \frac{1}{n!}\langle E_s[T U^{\otimes n}],\mathcal H_n(y)\rangle .
$$
收缩只对噪声指标。其二阶范数是系数张量 $E_s[T U^{\otimes n}]$ 的 Hilbert–Schmidt 范数除以 $\sqrt{n!}$。

先取 $B_i=I$，一般情形按每槽收缩。由[逐色 Wick](../../os/cluster.md#分量不等式)，$T=1$ 时每种配对的张量范数至多 $(\sqrt2\|A\|_{\rm HS})^{n/2}$。有一枚外腿时，与其相连的槽付 $\sqrt2 r_a$ 或 $\sqrt2 r_b$。两枚外腿时，它们彼此相连付 $\sqrt2 c$，否则各付一份 $r$ 的费用。不同对占不同槽，故这些范数可以相乘。至多 $(n+1)!!$ 种配对，除 $\sqrt{n!}$ 后只损失指数常数。结合高斯超收缩，所有非零系数的 $L^k$ 范数至多为 $C_{H,k}^{n+1}$ 乘 $1,r_a,r_b,c$ 中相应的一项。因此
$$
 \begin{aligned}
 P_t&=1+O(t),\qquad
 N_x=\sqrt t\sum_i w_i V_{xi} z_i+O(r_x t^{3/2}),\\
 F-cP_t I&=\tfrac t2\sum_{ij}w_iw_j\sum_{u,v}
    \operatorname{Cov}(s_a s_b^{\mathsf T},s_i^u s_j^v)
            (z_i^u z_j^v-\delta_{ij} Q_i^{uv})+O(ct^2).
 \end{aligned}                                                      \tag{7}
$$
$P_t^{-1}$ 也有统一 $k$ 阶矩。事实上先用 (7) 于精度 $T=4(k+1)t$，取 $t$ 足够小，$\|P_T\|_2\le2$。由[降级及反超收缩](../arm/report.md#整盒报告的负矩)，$\|P_t\|_{-k}\ge\|P_T\|_{3/4}$，后者由均值一及二阶矩有正下界。于是 $P_t^{-1}=1+O(t)$，先在更高固定阶使用同样估计即可。

将 (7) 代入 $C_t=F/P_t-N_a N_b^{\mathsf T}/P_t^2$。在四点协方差中，同组配对给 $-d_{ab|ij}$，两种跨组配对给 $W_{ai|bj}$ 及其转置，均乘相应的颜色收缩。设
$$
        R=\tfrac12\sum_{ij}w_iw_j d_{ab|ij}
                   (z_i\cdot z_j-\delta_{ij}\operatorname{tr}Q_i).
$$
则 $E_\gamma R=0$，由 $d_{ab|ij}\le cV_{ij}$ 有 $\|R\|_k\le C_{H,k} c$。写 $C_t=c I+tB+O(ct^2)$，一阶矩阵满足
$$
                       \operatorname{sym} B=-R I-M .                \tag{8}
$$
这里 $M$ 的确定项来自 $W_{ai|bi}$，将非各向同性报告直接当作只有线性外场会漏掉这一项。

对任意实矩阵 $U$，
$$
      0\le\|I+U\|_{\rm op}-1-\lambda_{\max}(\operatorname{sym} U)
                                                    \le\|U\|_{\rm op}^2/2 .
$$
下界用最大本征向量，上界先平方再用根号的切线。因此
$\|C_t/c\|_{\rm op}=1-t(R+\lambda_{\min}M)/c+O(t^2)$，仍有任意固定阶的余项。取 $p$ 次幂时二阶余项可由偏差平方乘 $C_p(1+\|C_t/c\|_{\rm op}^p)$ 控制。用 $P_t$ 或所给 $f_t$ 作密度，因均值均为一且 $\|f_t-1\|_2=O(t)$，一阶项只需取纯噪声平均。这就给 (3)。
