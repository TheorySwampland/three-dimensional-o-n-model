# 实恒磁源下同时控制所有高层的代价

**研究推导，待复核。** 固定[共同配平的原 GG](../diagonal/bulk.md)，$\epsilon=a_N,\ a_i=d5^{-i},\ g_i=e\sqrt{a_i},\ \ell_i=-\log g_i$。实物理质量平方增量 $t$ 与恒磁源 $H\in\mathbb R^3$ 各在一个固定紧集。边长为 $n=5^NM$ 个细格步，物理边长 $R=dM$，$V=R^3$。令 $K$ 为三个整数磁通周期，按[物理磁源](../insertion/burden.md)乘 $e^{R H\cdot K}$。本页先在每个充分大的固定 $N$ 取充分大共同容许环面。保持全部绕数，不改变配平。记无源概率为 $\mathbb P$，实倾斜后自身归一的概率为 $\mathbb P_H$。

## 一份同时的面惩罚

用[真粗面和理想标量](../guard/half.md#实面提升与角字符)的正向网格。最细真实面角 $F=db+2\pi m$，$dm=0$，写
$$
     X_N=F/g_N,\qquad
     X_i=Q_{ij}X_j,\qquad
     Q_{ij}=s^{-1/2}\mathcal Q_2^{(s)},\quad
     s=5^{j-i},\quad i\le j .
$$
$\mathcal Q_2^{(s)}$ 对 $s^3$ 个平移取 $s^2$ 份子面的和再平均。$X_i$ 是实闭面，不要求处在主支。置
$$
       L_i=\ell_i^5,\qquad
       B_i(X_i)=\sum_{p} L_i(|X_i(p)|-L_i)_+,\qquad
       B_{[h,N]}=\sum_{i=h}^N B_i(X_i).
$$
对充分大的 $h$ 有绝对的 $c>0$ 使
$$
    \boxed{\quad
        \log\mathbb E e^{c B_{[h,N]}}\le C V e^{-c'\ell_h^{10}},
            \qquad \mathbb E_H B_{[h,N]}\le C_H V .
          \quad}                                                     \tag{1}
$$
右边没有 $N-h$ 因子。确实 $Q_{ij}$ 行和 $s^{3/2}$，列和 $s^{-3/2}$，系数非负，二阶收缩，且 $Q_{ij}Q_{jk}=Q_{ik}$。对每层任意带号选择 $\sigma_i(p)\in\{-1,0,1\}$，$m_i=\sum_p|\sigma_i(p)|$，有
$$
 \begin{aligned}
     |(Q_{iN}^*\sigma_i,Q_{jN}^*\sigma_j)|
          &\le 5^{-3(j-i)/2}m_j,\qquad i<j,\\
     \left\|\sum_i L_iQ_{iN}^*\sigma_i\right\|_2^2
          &\le C_0\sum_i L_i^2m_i .
 \end{aligned}
$$
第一式在两边取绝对值后把 $\sigma_i$ 换成全一，即得常量 $5^{-3(N-i)/2}$ 配对另一份。第二式用 $L_i\le L_j$。逐面用
$$
 e^{cL(|x|-L)_+}\le 1+e^{cL x-cL^2}+e^{-cL x-cL^2}
$$
展开，按[真空实面的次高斯界](../gauge/order.md#有限环面)，只要 $c C_0\le1$，每项至多 $\exp[-\frac c2\sum_i L_i^2m_i]$。乘回逐面选择，面数 $3V a_i^{-3}$ 被 $\ell_i^{10}$ 指数吸收，得 (1) 第一式。

置 $C_e=e^2/(4\pi^2)$。恒源等于最细面上各方向系数 $g_N\epsilon H_i/(2\pi)$ 的线性读数，故
$$
     0\le\log\mathbb E e^{R H\cdot K}\le C_e |H|^2 V/2.
$$
下界来自反号对称。于是 $\operatorname{Ent}(\mathbb P_H\mid\mathbb P)\le\log\mathbb E e^{2RH\cdot K}\le2 C_e |H|^2V$，(1) 第二式由熵不等式。还可取固定 $B_*<\infty$ 使
$$
        \mathbb P_H(\mathcal K)\ge\tfrac12,\qquad
                           \mathcal K=\{|K|\le B_*R^2\}.            \tag{2}
$$
用 $H\pm e_i$ 的上界取尾即得，可将失败率取得 $C e^{-c V}$。$\mathcal K$ 中各层 $X_i$ 的三方向均值绝对值至多 $(2\pi/e)B_*a_i^{3/2}$。事实上面角平均为 $2\pi K_i/(R/a_i)^2$。下文只有在整张环面都需要修复时才用此条件。

## 预先限制所有理想标量

恢复复标量和 Haar 键。在原概率从 $N$ 到 $h$ 加各层[独立圆高斯核](../diagonal/witness.md#正律上的径向读数)，粗键暂按[实扫面版本 (3)](../guard/half.md#实面提升与角字符)生成，得到 $\widetilde U_i,\widetilde Z_i$。$\widetilde Z_N$ 是最细真实复标量。写
$$
     \mathcal S_{h,j}=\{|\widetilde Z_i(x)|\le\ell_i^2
                   \text{ 对全部 }h\le i\le j,\ x\}.
$$
对任意 $0\le\gamma\le1$，
$$
   \boxed{\quad
    \mathbb E_H[\mathbf1_{\mathcal K\cap\mathcal S_{h,N}}
                                     e^{-\gamma B_{[h,N]}}]
        \ge \tfrac12\exp[-C_H V(\gamma+e^{-c\ell_h^2})] .
   \quad}                                                           \tag{3}
$$
先在 $N$ 充分大、该层充分大体积下取
$$
          \Pr_H(|\widetilde Z_i(x)|>\ell_i^2)
                           \le C e^{-c\ell_i^3}
$$
及相应逐点八阶矩的统一界。由[实倾斜下理想读数的比较 (1)、(5)](../guard/charge.md#带振幅的角字符)即得。为看高次尾的阈值，取其中 $\delta_0$ 足够小，再以 $p=\lfloor c_0\ell_i^3\rfloor$ 用 Markov。这里允许磁通倾斜跨整个环面。

将所有标量视为实际 Lebesgue 坐标，辅助核给逐层差平方的负指数。标记所有越过上界的坐标 $(i,x)$，集合记为 $D$。每枚按实、虚部作整数平移送到 $[-1/2,1/2)^2$，其余不动。给定这些整数后平移保体积。令 $k_{i,x}$ 为被记录的二维整数。面表、全部键及 $\mathcal K$ 不变。负对数密度的增加至多
$$
     U=C\sum_{(i,x)\in D}\left(
             1+\ell_i^2+\sum_{(j,y)\in\mathcal N(i,x)}
                                     |\widetilde Z_j(y)|^4\right),
$$
其中 $\mathcal N$ 包含自身和共用一个跳跃或粗化高斯因子的所有坐标，数目一致有界。高斯核树输运的系数有定界，原格二次和四次系数在质量紧段一致有界，见[裸反项](../diagonal/counterterm.md)。将 $C$ 取大，$U$ 还同时支付编码权重
$$
                     \sum_{(i,x)\in D}
                              (\ell_i^2+|k_{i,x}|^2).
$$
由尾界和八阶矩，$\mathbb E_H U\le C V e^{-c\ell_h^3}$。因此在 $\mathcal K$ 上先用 Jensen，再对每个编码换元，得
$$
 \begin{aligned}
    \tfrac12 e^{-C_H V(\gamma+e^{-c\ell_h^3})}
       &\le\mathbb E_H[\mathbf1_{\mathcal K}
                                  e^{-\gamma B_{[h,N]}-U}]\\
       &\le \prod_{i=h}^N (1+C e^{-\ell_i^2})^{V/a_i^3}\,
             \mathbb E_H[\mathbf1_{\mathcal K\cap\mathcal S_{h,N}}
                                    e^{-\gamma B_{[h,N]}}].
 \end{aligned}
$$
最后一行的乘积至多 $\exp(CVe^{-c\ell_h^2})$，得 (3)。这一步单独完成所有标量限制，后续只改键并把这些标量坐标保持原值。
