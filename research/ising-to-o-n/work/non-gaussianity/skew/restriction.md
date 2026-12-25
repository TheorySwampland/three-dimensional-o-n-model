# 截点磁场沿布朗占用的限制只用碰到步列的削弱块

**研究推导，待复核。** 三维最近邻单位球面、固定有限整数 $N\ge3$、偶周期磁化率端点、W。对[普通磁端取样](../plateau/permutation.md#普通磁端取样)加上[普通桥上的余磁逼近](../replica/smoothing.md#二阶逼近)所用的内尺度假设，特别有[两项三荷内向界](../replica/majorization.md#假设与结论)。此页不要求任何更大的外尺度。先取热力学极限，再取格距极限。

## 设置与结论

令 $V=Q_{1/10}$，两个取端母窗 $f,g$ 非负非零光滑紧支，支在三个坐标均大于一处。用[单截点耦合](sheet.md#结论)，只须保留一枚截点、正负段、选中块 $C$、削弱开边表 $F$、耗尽步列和绝对值，不用其余秩。格点磁场用 $\sqrt2 s^1$，其绝对值为 $\sqrt2 r_i$。写 $Y^0$ 为中间态磁场，$L$ 为对应桥占用。$L$ 使用 $\Delta/(4\pi)$，与牛顿高斯场 $Y^0$ 独立。令 $F$ 中不碰步列任何点的块为外块，其余为内块。保留外块按实际公平号相加的磁场 $E$。$C$ 外的磁场记作 $B$，它只用外块。两者都按完整的格点绝对值计，不乘削弱因子。可保留任意有限份只用外块的磁场，只须其选择在抽 $F$ 符号以前给定，允许依赖 $\omega$。

记 $\eta_\epsilon$ 为非负对称光滑紧支近似单位，以下标 $\epsilon$ 表空间卷积。对实光滑紧支 $v$ 支在 $V$，在任意共同极限中有
$$
   \boxed{\qquad
    \int v E_\epsilon\,dL\longrightarrow0,\qquad
    \int v B_\epsilon\,dL\longrightarrow0,\qquad
    \int v (\mu^--\mu^+)_\epsilon\,dL
                          \longrightarrow Y^0(vL)
                        \quad\text{于 }L^2 .
           \qquad}                                                 \tag{1}
$$
其中 $\mu^-,\mu^+$ 分别为已翻和未翻的磁测度，$Y^0=B+\mu^--\mu^+$。右边是条件于 $L$ 的普通高斯限制，协方差为 $G(vL,wL)$，核 $G(x)=|x|^{-1}$。特别，给定这两段磁测度即能恢复占用上的这一份有号高斯场，因为 $L$ 本身可由[两段交量 (7)](../plateau/permutation.md#同一块两段的交量)读取。这里 $V$ 不必位于 $\{g>0\}$。

写 $G(h,h)$ 也用于有限能量测度，$\mathscr H_L$ 为 $vL,\ v\in C_c^\infty(V)$ 在该范数下生成的闭线性空间。设 $\Pi_L$ 为相应正交投影。对任一实光滑紧支 $h$，不限支撑，有
$$
   \boxed{\qquad
       \mathbb E[E(h)^2\mid L]\le\|(1-\Pi_L)h\|_G^2,\qquad
       \mathbb E[(Y^0(h)-E(h))^2\mid L]\ge\|\Pi_L h\|_G^2 .
          \qquad}                                                  \tag{2}
$$
同式可用于 $B$ 及上述任意外块子集。这是二次型次序。

## 保留真实路径的逼近

用 $R$ 表格距尺度，$\alpha=1/\sqrt2,\ m_R=R^3 b_R$。依[步列权 (1)](../arrival/exposure.md#路径权)在耗尽末点补独立参数。用 $p_i$ 表原末削弱量，在末点另改用补出的值，得到 $\widetilde p_i$。写
$$
       T_i=r_i^2(1-\widetilde p_i^2),\qquad
       \widehat X_i=\sqrt2 r_i\widetilde p_i\sigma_i,\qquad
       \widehat L_R=\frac1{\alpha m_R}\sum_i T_i\delta_{i/R}.
$$
特别 $T_i$ 在步列以外为零。取
$$
       Z_R=\frac{\sqrt3}{\alpha R^3\sqrt{k_R}}
                     \sum_i v(i/R)T_i\widehat X_i .
$$
按[余磁二阶逼近 (1)](../replica/smoothing.md#二阶逼近)，在配对实验中，$Z_R$ 与
$\int v (\widehat X_R)_\epsilon\,d\widehat L_R$ 的差在迭代极限中于二阶均方趋零。$\widehat X_R$ 按普通磁窗规范。真三荷与二荷定标的比值已在上式给出 $\sqrt3$，而占用规范另外给 $1/\alpha$。余图实轴取为被扣时间的第一轴即可，因为配对实验在给定路径和真实时间后所用的是整个余图球面律。

因此在耗尽实验中，对每个 $\delta>0$，
$$
    \lim_{\epsilon\downarrow0}\limsup_R
       \Pr\left\{\left|Z_R-
              \int v (Y_R^0)_\epsilon\,d\widehat L_R\right|
                            >\delta\right\}=0 .                     \tag{3}
$$
确实[步列权 (1)](../arrival/exposure.md#路径权)的密度矩先把原来的概率逼近传过来。然后用[补回绝对值](../arrival/exposure.md#三维占用)在固定 $\epsilon$ 下换成 $Y_R^0$。在所需紧区的所有平移窗上可以用同一份确定正包络控制绝对误差，所乘占用总量紧。补抽的末点至多改变 $1/(\alpha m_R)$ 的占用，$\widehat L_R$ 的极限仍为 $L$。

## 同时翻转外块

维持 $F,\omega$、步列、各削弱量及所有绝对值不变，将全部外块反号。由于采用[给定补开后仍公平](../arrival/attachment.md#逐块补开)的那一份联合律，中间态边缘保持。$Z_R$ 只用内块号，故它逐样本不变。于是对翻转前、后的两份场用 (3)，相减除二得
$$
           \int v E_\epsilon\,dL\longrightarrow0
                              \quad\text{依概率}.
$$
这里固定平滑半径先取共同格距极限。紧性和联合读数的保持可对平移窗的一阶、二阶导数用普通磁矩界和 Sobolev 嵌入。具体因外块系数从全部块的读数逐项删去，条件在抽号以前作二阶 Jensen，或者把外块场写成翻转前后两份整场的半差，即得所需矩。对任意预选外块子集同理。

对于未翻和已翻的两份整场，联合占用的边缘极限各自都是独立牛顿高斯场与参考桥。故对任一份都有
$$
   \mathbb E\left[\left|\int v Y_\epsilon^0\,dL-
                                   Y^0(vL)\right|^2\right]
      =\mathbb E\|\eta_\epsilon*(vL)-vL\|_G^2
                                           \le C_v\epsilon .        \tag{4}
$$
确实 $L(dx)L(dy)$ 的均值密度在所用紧区至多 $C G(x-y)$，只须按两次访问次序积分热核。牛顿能量因而可积。差的核在 $|x-y|\le C_\eta\epsilon$ 用 $C G(x-y)$，在其外用 $C\epsilon^2|x-y|^{-3}$，后者由对称核的 Taylor 展开得到。两段乘上述密度后积分都是 $O(\epsilon)$。于是外块场的积分本身有二阶均方极限，只能为零。对 $B$ 同理，证明 (1)，两份零极限的均方误差也至多 $C_v\epsilon$。

最后 $E$ 与 $Y^0-E$ 在给定 $L$ 下不相关。给定格点步列和开边资料，二者来自互不相交的独立公平块号，乘步列占用的有界连续函数后取极限即得。因此由 (1) 及给定占用后的高斯场协方差，
$$
    \mathbb E[E(h)^2\mid L]\le
           \mathbb E[(Y^0(h)-Y^0(vL))^2\mid L]=\|h-vL\|_G^2 .
$$
交叉项为零的使用可先固定平滑度，取 $L$ 的有界质量截断，在可数稠密窗上的条件不相关性即足够，最后用 (4) 去掉平滑度。于可数稠密的 $v$ 上取下确界给 (2)。平滑测试一致逼近时因局部牛顿能量有限，故对每个这样的 $L$ 稠密性成立。这里没有把占用上的零限制推广成某个固定邻域内的零场。
