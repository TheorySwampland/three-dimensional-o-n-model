# 只用线性重叠正性恢复极限的全部近距界

**研究推导，待复核。** 取[实际平方和有界时的一阶重叠式](bubble.md)的连续极限。下文只要求其中 (4) 的正性，允许 $\sigma>0$。保留 $G$ 的局部平方可积性、[径向正质量混合](boundary.md#分解及尺度)、滑动比较及 $\mathcal A$ 的共同平移不变性、正测度性和[两对半正定性](cross.md#两个重叠可单独读取)。不要求极限 $G$ 的上幂小于三半。

## 一组加相反的势

在固定大盒内把 $G$ 看成卷积限制算子。取实连续紧支势 $w$ 满足
$$
           \|G^{1/2}wG^{1/2}\|_{2\to2}<1,
                  \qquad R_w=(1+wG)^{-1}.
$$
对非负连续紧支窗有
$$
         \boxed{\quad\mathcal A(R_w f,R_{-w}g;a,b)\ge0.\quad}       \tag{1}
$$
这里与下文的 $G$ 乘连续窗仍指完整的卷积，最后在所有窗、势的支撑之外无需读逆变换。$R_w$ 在 $L^2$ 上存在，且对连续窗所得函数仍连续，由 $G:L^2\to C$ 即知。

取 $\mathcal L_\sigma$ 对 $\widetilde Q_X(w)$ 的限制。在零附近
$$
 \mathcal L_\sigma(e^{-r\widetilde Q_X(w)})
     =e^{r^2\sigma^2\|w\|_2^2/2}
      \mathbb E_G e^{-r Q_X(w)}
               \,\mathcal A(R_{rw}f,R_{-rw}g;a,b).
$$
确实白噪声独立，两个磁坐标的 Wick 平方带相反的势。按各色链和圈求和同[两个势的 Laplace 公式](../virial/resolvent.md#允许负质量的范围)。每个变分只作用相应坐标，作用在平方项后与外窗配对得 $f-rw G R_{rw} f=R_{rw} f$ 或相反号版本。高斯因子和逆变换在略大于闭单位盘内解析，因平方可积性给出 Hilbert–Schmidt 性。于是 Taylor 级数绝对收敛到 $r=1$，用 (4) 于指数一半的 Taylor 截断的平方，再按总阶的绝对收敛即得 (1)。光滑测试用一致逼近延拓到连续窗，所用协方差盘可略缩。特别，任何独立白噪声的方差在 (1) 中都不收费。

## 小窗的一根腿

在固定紧盒 $K$ 内取非负连续概率窗 $p$，写 $H=\sup_{\operatorname{supp}p} Gp$。取一枚支撑略大的固定非负光滑窗 $F$，使 $1\le GF\le C$ 于 $K$。则对任意非负 $a,b$，
$$
              \mathcal A(p,p;a,b)
                   \lesssim H\,\mathcal A(F,p;a,b).                 \tag{2}
$$
取 $w=c p/H$，其中 $c$ 是小固定数。由 Schur 检验，
$\|G^{1/2}w G^{1/2}\|\le c$，也可在 $p>0$ 处用 $p$ 作加权一致范数的分母，此时 $wG$ 的行和至多为 $c$。因此
$$
     p\le R_{-w}p\le(1-c)^{-1}p,\qquad
      R_w F=F-wG R_w F,\qquad
      G R_w F\ge1/2\quad\text{于 }\operatorname{supp}p .
$$
末式由 $GR_w F=(1+Gw)^{-1}GF$ 的几何级数在该支撑上一致控制，先取 $c$ 使 $Cc/(1-c)\le1/2$。将 (1) 用于 $f=F,g=p$，用 $\mathcal A$ 的非负性分别放缩两项即得 (2)。

记 $S(f,g;h,k)=\tfrac12[\mathcal A(f,h;g,k)+\mathcal A(f,k;g,h)]$，有
$$
 \boxed{\begin{aligned}
  \mathcal A(p,p;F,F)+\mathcal A(p,F;p,F)&\lesssim H,\\
                 \mathcal A(p,p;p,F)&\lesssim H^2,\\
                 \mathcal A(p,p;p,p)&\lesssim H^3 .
 \end{aligned}}                                                     \tag{3}
$$
确实 $\mathcal A(F,F;F,p)\lesssim1$ 由共同平移平均，因为 $p$ 总质量为一，故首行的第一项由 (2) 给出。置 $U=S(p,p;p,F)$、$V=S(p,p;F,F)$、$d=S(p,p;p,p)$。再由 (2) 有 $d\lesssim H U$。两个位置一组用 Cauchy 给
$$
             U^2\le dV,\qquad
             V^2\le4 S(p,F;p,F)^2
                         \le4U S(F,F;F,p)\lesssim U .
$$
故 $U\lesssim H V$，$V\lesssim H$，包括零值。这样得到 (3)，特别是**两组各取一枚**近腿的界也从同组的线性势恢复。

## 合并距离

记 $a_l=|B_l|^{-1}\int_{B_l}G$，$B_l$ 为半径 $l$ 的欧氏球。若 $p$ 是半径 $l$ 球内、密度至多 $C l^{-3}$ 的概率窗，则 $H\lesssim a_l$，由位置单调性和体积比较即可。因各单坐标边缘在紧区对体积绝对连续，允许用球或立方体的等概率窗。把[四个位置按合并距离的界 (1)](../virial/join.md#两类合并)在连续测度上逐字应用，所有 $S$ 的半正定性、平移与逐项非负性均保留。每个局部四阶量的三分之一次幂按 (3) 付 $C a_l$。于是对任意紧区内的四个标号、任意森林及所指定的边长上界 $l_e\le1$，
$$
        \mathcal A\{\text{各边均满足上界}\}
                     \lesssim\prod_e l_e^3 a_{l_e}.                 \tag{4}
$$
对 $\mathcal A$ 所需的近对角上界，可由三个非负配对亏损之和放大后使用合并估计。若另有 $G(x)\lesssim |x|^{-\rho}$，$1<\rho<3/2$，则每枚合并至多付 $C l_e^{3-\rho}$。正规尺度还可使用[近等势球壳 (2)](star.md#一族近乎等势的概率窗)，因 $H\lesssim a_l$ 对壳厚度一致，(3) 的常数同样不损失。
