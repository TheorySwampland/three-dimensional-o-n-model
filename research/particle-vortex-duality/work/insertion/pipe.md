# 一次方环管绕数精确读出磁质量

**条件定理，研究推导待复核。** 三维最近邻零场铁磁 XY。用[方环管](annulus.md)的 $W,\mathcal R(D,w),E_q(r)$，$\beta_c=\beta_\chi$。假定临界标准柱固定端曲率一致有界。实际逆温 $b\in[\beta_c/2,\beta_c]$，记格步磁质量 $m=m_{\rm ax}(b)$。取 $w\ge256$ 为四的倍数，$D\ge64w$。常数 $c,C$ 与这些尺寸和实际温度无关。

## 方环管的夹逼

令 $r=\lfloor w/64\rfloor$。对每个整数 $q$，
$$
 \boxed{\quad
    8(D-17w-1)E_q(w/4)-C
       \le -\log\Pr_{\mathcal R(D,w)}(W=q)
       \le 8(D+\lfloor w/2\rfloor)E_q(r)+C .
            \quad}                                                     \tag{1}
$$
特别地，$q=1$ 时
$$
 \boxed{\quad
     \left|-\frac1{8D}\log\Pr(W=1)-m\right|
         \le C\left(\frac{w m+1}{D}
                       +\frac{\log(2+w m)}w\right).
              \quad}                                                   \tag{2}
$$
对任何列 $R\to\infty$ 使 $R m\le M<\infty$，可以令 $w/R\to\infty$、$D/w\to\infty$，得到
$$
         -\frac R{8D}\log\Pr(W=1)=R m+o(1).
$$
也可以先固定这两个几何比取格距极限，再送几何比至无穷。这里用真空整数流在**普通自由子图**上的一次绕圈概率，无需周期识别或指定磁场的谱权。原格不要求先有共同标度极限。更一般地，$1\le |q|\le w^2$ 时，
$$
   \boxed{\qquad
       c\exp\{-C D(|q|m+|q|^{3/2}/w)\}
         \le\Pr(W=q)
         \le C\exp\{-c D(|q|m+|q|^{3/2}/w)\} .
            \qquad}                                                   \tag{3}
$$
当 $|q|>w^2$ 时上界可改为 $C e^{-cD|q|}$。没有将 (2) 的精度推广为所有荷数的统一相对误差。

## 在一段直柱两端加铁磁网络

设横截面 $[-w,w]^2$ 侧壁自由，$T$ 是两端各含一半面内作用的[正自伴角转移](../../../ising-to-o-n/work/lee/spectrum.md#传递算子)，$P=T/\|T\|$，正首向量 $\psi$ 取二范数一。记 $v(x)=\exp(V(x)/2)$，$V$ 是该截面角表 $x$ 的全层面内作用。$v$ 在自由端点补足另半层。取 $h=32w$。给非负实连续函数 $D_0(x,y)$，在两张角表上的联合 Fourier 级数绝对可和且各系数非负。置
$$
                    D_1(x,y)=v(x)D_0(x,y)v(y).
$$
则
$$
     \boxed{\quad
           \int P^h(x,y)D_1(x,y)\,dx\,dy
                      \le C\langle\psi,D_1\psi\rangle .
                  \quad}                                              \tag{4}
$$
这里 $D_1$ 在右侧作积分算子，$dx,dy$ 为积 Haar 概率。两端可被任意有限铁磁图共同连接，只要扣去 $v$ 后的核同时满足点态和 Fourier 系数的两种非负性。常数不依赖所接的图。

写 $t_j=\langle v,P^j v\rangle$，$t_\infty=\langle\psi,v\rangle^2$。先令 $p_h(x,y)=v(x)P^h(x,y)v(y)/t_h$。切去这段自由柱中部两相邻层之间的边，所得两端边缘分别为 $p_-(x),p_+(y)$。按[中部删边的密度比较 (4)](annulus.md#删去中部后控制核的总范数)，
$$
                         p_h(x,y)\le C p_-(x)p_+(y).
$$
所有删边端点在半径 $w+1$ 的盒内，距两端均至少 $16w-1$，故比较常数由固定比例柱曲率给出。取 $p_\infty(x)=v(x)\psi(x)/\langle v,\psi\rangle$。对 $D_0$ 积分，先用非负性，再用非负 Fourier 系数和 Ginibre 增边，将切开的两半**各自**向内延长到半无限自由柱，
$$
                     \mathbb E_{p_h}D_0
                   \le C\mathbb E_{p_-\otimes p_+}D_0
                   \le C\mathbb E_{p_\infty\otimes p_\infty}D_0.       \tag{5}
$$
还须控制 $t_h/t_\infty$，不能假定两枚自由端的首态权有绝对下界。

为此令 $G_k=(P^k v)/v$。它是加长 $k$ 步的归一角权，非负且 Fourier 系数非负，因为除去 $v$ 只去掉原端的半层面内权。则
$$
          \frac{t_{h+2k}\,t_h}{t_{h+k}^2}
           =\frac{\mathbb E_{p_h} G_k(x)G_k(y)}
                  {\mathbb E_{p_h}G_k(x)\, \mathbb E_{p_h}G_k(y)}
           \le C .
$$
分子切开后不超过两枚单端均值的乘积乘 $C$，这些单端均值在补回中部边时由 Ginibre 只会增大。固定截面，令 $k\to\infty$ 即得 $t_h/t_\infty\le C$。代回 (5) 得 (4)。该消去端点常数的方法不涉及全角表的最小密度。

## 让荷通过整段直管

取[四扇区分解 (3)](annulus.md#四个相同核)的一枚核 $K$。在 $x=\pm(D-w-1)$ 两处露出完整横截面。两面之间是长度
$\ell=2(D-w-1)$ 的直柱。截面上的边各取半强度分配给内、外两段。余下两个角部互为镜像。于是
$$
                     K/\|T\|^\ell=B^*P^\ell B=:A_\ell ,
$$
$B$ 是从斜面角表到完整横截面的角部积分核，包含该截面半层权 $v$。$B$ 保持整体荷，且 $D_1=B B^*$ 在去掉 $v(x)v(y)$ 后是两端和共同斜面的铁磁积分，满足 (4) 的两个正性条件。由 $P$ 正自伴，
$$
 \begin{aligned}
   \|A_{\ell,q}\|_{\rm op}
       &\le e^{-(\ell-h)E_q(w/4)}\,
                                \|B^*P^h B\|_{\rm op},\\
   \operatorname{Tr} A_{\ell,q}
       &\le e^{-(\ell-h)E_q(w/4)}\,
                                      \operatorname{Tr}(B^* P^h B),\\
   \operatorname{Tr}(B^*P^h B)
       &\le C\|B^*\psi\|^2,\qquad
              A_\ell\succeq |B^*\psi\rangle\langle B^*\psi|.
 \end{aligned}
$$
下标 $q$ 表示在斜面荷 $q$ 扇区上取限制。第一、二式只在该扇区保留 $h$ 步，其余按 $E_q$ 估计。第三式是 (4) 及中性首态。于是
$$
            \frac{\operatorname{Tr} A_{\ell,q}^4}
                 {\operatorname{Tr} A_\ell^4}
                     \le C^4 e^{-4(\ell-h)E_q(w/4)} .
$$
这正是 (1) 的左边所需上界。右边已由[带荷反射帽](annulus.md#两个反射帽与有荷测试向量)证明。由[有限横宽一荷能量](../thermal/strip.md#有限横宽一荷能量与轴向质量的定量比较)，
$m\le E_1(s)\le m+C s^{-1}\log(2+sm)$，代入得 (2)。

## 对荷的估计

设直柱半宽 $4s$ 与 $w$ 同阶，先取 $q>0$。[整数荷凸性](../../../ising-to-o-n/work/lee/spectrum.md#傅里叶系数与凸性)给 $E_q(s)\ge q E_1(s)\ge qm$。按[体增压上确界](../../../ising-to-o-n/work/lee/potential.md#无限柱和横向平铺)及其三次上界，
$$
                  E_q(s)\ge q u-C w^2 u^3\qquad(0\le u\le c_0).
$$
体增压先按增边上盖到临界。取 $u=c_1\min(\sqrt q/w,1)$ 得
$$
                  E_q(s)\ge c q\,\big(m+\min(\sqrt q/w,1)\big).
$$
反过来，若 $q\le c_2 w^2$，$c_2$ 取得充分小，在横截面内放 $q$ 个互不交、半宽 $4s'$ 的自由小截面，$s'\asymp w/\sqrt q$。用[横向拼接 (2)](../../../ising-to-o-n/work/continuity/charge-slow.md#二横向拼接和纪录半径)各放一荷，有
$$
        E_q(s)\le q E_1(s')\le q m+
             C\frac{q^{3/2}}w\log(2+wm/\sqrt q)
                  \le C'(qm+q^{3/2}/w).
$$
最后一个不等式用 $\log(2+x)\le C(1+x)$。当 $c_2w^2<q\le w^2$，由 $E_{2k}\le4E_k$ 与荷能量单调性只用固定次数倍增即可，或把前一估计按二幂向下回移。有限个起始尺寸可增大常数。由此和 (1) 即得 (3)。

由上面的显式误差，在 $R\to\infty$、$D/w\to\infty$ 且 $Rm\le M$ 时，对同时增长的 $q>0$，只要 $w/(R\sqrt q)\to\infty$，仍有
$$
                -\frac R{8D q}\log\Pr(W=q)=R m+o(1).
$$
这只涉及稀荷区；(3) 的一般范围允许第二项同样大甚至占主导。
