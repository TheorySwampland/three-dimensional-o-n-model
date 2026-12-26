# 极矢量局部响应的一次位置矩

**条件引理，研究推导待复核。** 固定三维共形磁场，取[有界粗高斯读数](../exit/broad.md)的 $m,\omega,R_F$ 与截止 $b\ge8$。设 $K=(K_a)_{a=1}^3$ 是单位球内的普通读数，内部正交不变，按空间正交变换作极矢量。$p>2$。记 $\pi_{\rm pr}$ 为径向态中所有能量不超过四的原初空间的投影。则有只依赖基场的 $\eta>0$、有限的 $B$，对任意小的 $\vartheta>0$ 及 $0<s\le1$，
$$
   \boxed{\quad
      \left|\int y_a\langle K_{a;s,y}R_F\rangle\,dy\right|
        \le C_{\vartheta,p}m^B\omega^{1-\vartheta}
           \left(s^{4+\eta}\|K\|_p+\|\pi_{\rm pr}[K]\|_{\rm rad}\right).
        \quad}                                                     \tag{1}
$$
重复的空间指标求和，$K_{a;s,y}$ 是以 $s$ 为小球半径的归一平移伸缩。$B$ 可与 $\vartheta$ 无关。固定光滑复指数窗取 $m=\omega=1$。本估计只用原有的标量插入、振幅导数 $N$ 和远端投影，不增加矢量响应表。

## 去掉低能

由[截能生成元](../stress/radial.md#截能生成元)及有限谱带，在能量不超过四的空间内，非原初部分是平移像的和，原像能量不超过三。选固定的普通光滑磁多项式来准确实现这些有限维投影，支于单位球内部，见[径向准备](band.md#带任意精度的准备)。再对两个正交群平均，得
$$
             K_a=K_a^>+U_a+\partial_b Q_{ab}.
$$
$K^>$ 的径向投影在 $[0,4]$ 为零，$U$ 实现原初投影，$Q$ 为内部不变的二阶张量，$\partial_b$ 表整个读数物理平移的导数。由有限维线性代数，$\|U\|_p\le C_p\|\pi_{\rm pr}[K]\|_{\rm rad}$，而 $K^>,Q$ 及 $\partial Q$ 的相应范数至多 $C_p\|K\|_p$。$\partial Q$ 的低谱确实只来自 $Q$ 的 $[0,3]$ 投影，因为 [生成元的移带公式](../stress/radial.md#截能生成元)对球内平滑词的导数成立。

$U$ 的贡献用普通二阶界及[高能远端估计](../exit/broad.md#插值与结论)。对 $\partial_b Q_{ab}$，平移到小球后有 $(\partial_b Q_{ab})_{s,y}=s\partial_{y_b}Q_{ab;s,y}$，故分部积分得到
$$
                    -s\int\langle Q_{aa;s,y}R_F\rangle\,dy .
$$
内积在此按协方差取，远端界保证边界项消失。迹是两群不变量，用[标量积分估计 (2)](../exit/broad.md#插值与结论)，得 (1) 的第一项。以下只处理 $K^>$，仍写成 $K$。

## 一枚接触腿的两项

令 $F=G(S)$、$S_j=\Phi(\varphi_j)$，记
$$
    A_j^i(y)=\langle\phi^i(y)\partial_jG(S)\rangle,\qquad
    A_{j,a}^i(y)=\langle(\partial_a\phi^i)(y)\partial_jG(S)\rangle .
$$
第二式先在测试删去中心小球后按径向态读。在半径 $r$ 的孔上，$A_j^i$ 及 $A_{j,a}^i$ 到无孔极限的误差分别为
$$
                 O(\mathcal A r^{3-2\Delta}),\qquad
                 O(\mathcal A r^{2-2\Delta}),\quad
          \mathcal A=C_{\vartheta,p}m^B\omega^{1-\vartheta}.
$$
事实上用[删环的导数界 (8)](../exit/broad.md#各环上的导数)乘径向范数 $C r^{-\Delta}$ 或 $C r^{-1-\Delta}$，二进求和即可。$\Delta<1$ 保证第二式也有严格正幂。第二个极限正是第一个的分布导数。为此把孔换成光滑挖孔，以 $y$ 移动其中心时，求导落在孔上至多多付 $C/r$，一枚环窗乘二阶导数的二阶范数至多 $C\mathcal A r^{2-\Delta}$，再与点腿配对趋零。其它项按分离变分求导，最后送孔径至零。

取 $\eta$ 严格小于 $2-2\Delta$、最低奇层以上的间隔、奇谱在 $\Delta+1$ 以上的间隔和四以上的间隔。对 $|y|\le C m$ 有
$$
 \begin{aligned}
       \langle K_{a;s,y}F\rangle
          =s^4\left(
              c_1\sum_{j,i}\partial_a\varphi_j^i(y)A_j^i(y)
               +c_2\sum_{j,i}\varphi_j^i(y) A_{j,a}^i(y)
                    \right)+O(\mathcal A\|K\|_p s^{4+\eta}),         \tag{2}
 \end{aligned}
$$
其中 $c_1,c_2$ 只依赖 $K$ 和基场，绝对值至多 $C_p\|K\|_p$。

取 $\eta_1>\eta$ 仍满足刚才的严格不等式。从 $r=c_0s$ 开始逐壳打开 $F$，用[一次 Taylor 和余项 (7)](../exit/broad.md#各环上的导数)。高能态传播到半径 $r$ 给 $(s/r)^{4+\eta_1}$。二阶余项花费 $C\mathcal A r^{6-2\Delta}$，比 $r^{4+\eta}$ 更小。对线性项，把一枚环窗和 $K_{a;s,y}$ 放入半径 $4r$ 球中，所得奇态范数至多
$$
                      C_p\|K\|_p(s/r)^{4+\eta_1} r^{3-\Delta}.
$$
这用[高能与普通环窗的乘积估计](band.md#外测存在时仍可截断谱)，其中普通 $K$ 只要略高于二阶的矩，处理方式同[单腿局部积分](../exit/broad.md#点腿与近端积分)。最内球各式删去比值幂，直接用普通矩。

把窗系数以 $y$ 为中心展开到一次。对常数项，球内奇态为空间极矢量。其在 $\Delta+1$ 及以下只可能是 $\partial_a\phi^i$，因为原初矢量能量至少二，最低奇层仅为两色磁态，见[酉界 (3)](../stress/radial.md#截能生成元)及[最低磁层](../stress/fusion.md#只假定共形子列时)。一次项已多付 $r$，只须留下最低磁层 $\phi^i$，空间张量由正交不变性收缩为 $\partial_a\varphi_j^i$。内部指标都由唯一的不变二阶张量收缩。于是主项系数的共同尺度是
$$
         r^{3-\Delta}r^{1+\Delta}
                =r^{3-\Delta}r\,r^\Delta=r^4.
$$
剩余部分分别传播能量至少 $\Delta+1+\eta_1$、$\Delta+\eta_1$；二次窗余项已多付 $r^2$，只须传播 $\Delta$。配对外端 $\partial_jG(S_{8r})$ 再逐壳展开，正如[单腿传播](../exit/broad.md#点腿与近端积分)，最高所需的求和是
$$
                \sum_{t\ge8r}^{\rm dyadic}t^{2-2\Delta-\eta_1}
$$
直至固定小半径，其和有界。最外部留孔测试直接用高能余量。把两份主项中的点腿配对换到无孔所付的误差由上段控制。因此每壳余量至多 $C\mathcal A\|K\|_p(s/r)^{4+\eta_1} r^{4+\eta}$，可求和。主项系数按[定比壳](terminal.md#加权配对)补成无穷级数，遗漏尾部只付 $O(s^{\eta_1})$，即得 (2)。

## 尺度等式

以 $y_a$ 乘 (2) 并积分。第二主项给 $-\Delta N(F)$，由
$$
           0=\left.\frac d{dt}\right|_0
                   \mathbb E\,G\!\left(
                  \left(\int\varphi_j(y)e^{t\Delta}
                                      \Phi(e^t y)\,dy\right)_j\right)
$$
直接得到。导数也可全部转到平滑窗上计算，再用上面已得的分布导数。第一主项由分部积分给 $-(3-\Delta)N(F)$。因此对 $R_F$ 两者均消失。在 $|y|>C m$，两端各自的径向传播给
$$
             |\langle K_{a;s,y} R_F\rangle|
                \le C\mathcal A\|K\|_p(s/|y|)^{4+\eta}|y|^{-b}.
$$
原点选择和上式中的固定常数可依照支撑宽度调整。乘一次位置仍可积，(1) 得证。整个推导同样适用于固定光滑复指数窗，在固定复振幅紧集上均匀，逐次取系数即可用于固定阶磁矩。
