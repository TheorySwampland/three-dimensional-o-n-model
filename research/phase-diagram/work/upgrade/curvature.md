# 不必估任意场的局部二阶差

研究推导，待复核。取[活动星的两步估计](moment.md#三维最近邻)中的三维齐次最近邻周期图。记 $V$ 为体积，$P=\sum_x P_x$，$J_{ij}=\gamma$，被动强度为 $K$。令
$$
  g=\frac{E_0|P|^2}{V},\qquad
  B_{jk}=\operatorname{Cov}_0(T_{jk},|P|^2),
  \qquad B=B_{0,e_1},\quad d=B_{00}.
$$
以下只在 $N=3,4$ 使用。$B_{jk}$ 包含两枚重合的真标签，是**零场**量。$B_{jk}\ge0$ 是活动块的正关联。

## 一条足够判据

写 $f=e_0-\frac16\sum_{x\sim0}e_x$，其中 $e_x$ 在此表示点质量，$P_f=\sum f_x P_x$。设在 $\gamma\ge\beta$ 的一个小右邻域，$\beta-q_*\le K\le\beta$，有统一常数使充分大二次幂周期上
$$
   \boxed{\qquad
       \operatorname{Cov}_0(|P_f|^2,|P|^2)
                       \le C(g+B).
        \qquad}                                                    \tag{1}
$$
则 $M(\beta,\beta-q_*,0)=0$ 蕴含各向同性图上存在 $b>0$ 使 $m_*(\beta+s)=0$，$0\le s\le b$。这已经能排除起点处允许被动块真减键仍无序的假设。无需对所有振幅表或正场作 (1)。

确实在[两步式 (1)](moment.md#一步和两步)固定有限周期，先除去 $h^4$ 令 $h\downarrow0$。旋转给 $4H_{jk}/h^2\to B_{jk}$，$4D/h^2\to d$，$2M/h\to g$。因此
$$
      B^2\le C d\left(d+g+\frac1{36}\sum_{j,k\sim0}B_{jk}\right).
$$
而
$$
        \frac1{36}\sum_{j,k\sim0}B_{jk}
             =2 B-d+\operatorname{Cov}_0(|P_f|^2,|P|^2).
$$
由 (1) 得 $B\le C'(d+g)$。按[被动块支付](tail.md#离开最近邻的一族完整结论)或先除去同一场平方取极限，有
$$
              \partial_\gamma g=3 B
                     \le C''(-\partial_K g+g).
$$
沿 $\gamma$ 增加 $s$ 同时 $K$ 增加 $C''s$，再以同一 $K$ 单调方向补到 $\beta$，故 $g(\beta+s,\beta)\le e^{C''s}g(\beta,\beta-q_*)$。在左端把 $K$ 再升到 $\beta+s$ 只会减小 $g$。

由基点零磁化，$g(\beta,\beta-q_*)/V\to0$。否则以活动平面转动不变和有界性，沿子列 $V^{-1}\sum X_i$ 大于某个固定正数的概率有固定正底，乘任意正场给出矛盾。左端则已改为各向同性周期，在有序温度上 $g/V$ 沿二次幂周期有正极限，见[有序周期的磁化平方](../thermal/casimir.md#结论)，这里仅使用零阶结论。故得所述推论。同一论证允许在 (1) 右端另加 $o(V)$ 的统一余量。

## 真正要检验的符号

若用 $z_x=X_x+\mathrm iY_x$，$z_u=\sum_x u_x z_x$，$\mathbf1$ 为全一表，则因 $f$ 总和为零和平移不变性，
$$
   \operatorname{Cov}_0(|P_f|^2,|P|^2)
       =\kappa_4(z_f,z_{\mathbf1},\bar z_f,\bar z_{\mathbf1}).
$$
这不是[同侧二阶半正定形式](../disorder/mixed.md#一个半正定二次型)所给的 $\kappa_4(z_f,z_f,\bar z_{\mathbf1},\bar z_{\mathbf1})\le0$。一般图、一般非负场表下的混合四阶非正已有[十二点圆周反例](../dilation/spectrum.md#圆周的例子)。该反例未使用此处的齐次表，也没有使用 $f$ 的特定形状。

若只希望把同一判据直接接到正场，[两步式 (7)](moment.md#三维最近邻)中只需同一个 $f$ 满足 $\Delta |P_f|^2\le C(A+hM)$，其中 $A=\Delta T_{0,e_1}$。这时[压强积分](tail.md#离开最近邻的一族完整结论)把零磁化传到整条活动边强度区间，结论比只回各向同性稍强。两个版本均未证明。
