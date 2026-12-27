# 双向尺度检验的五次估计和峰值的任意幂控制

**条件推导，待复核。** 沿用[同参场](distance.md)的内部参数闭区间 $I$、原格时刻 $t(q)$、速度模 $w=|v|$ 及未加长尺度族的同参距离 $\delta$。在[多尺度检测](distance.md#同一份磁场上的多尺度两点检验)中再允许负的 $u$，分母中的 $u$ 改成 $|u|$，只要求 $t+u$ 在原始固定格长门槛以后，记所得最近距离为 $\Delta_\theta^\pm,\Delta_{\log}^\pm$。取 $0<\theta<1$。同一组固定的反射 Gram 及其倍率足够。

## 结论

在 $I$ 上有
$$
 \boxed{\begin{aligned}
      w(t)&\le C_\theta\big(\Delta_\theta^\pm(t)\big)^{(5-\theta)/(1+3\theta)},\\
      w(t)&\le C \big(\Delta_{\log}^\pm(t)\big)^5
                                    \log^4(e/\Delta_{\log}^\pm(t)).
 \end{aligned}}                                                    \tag{1}
$$
另取任意足够短、长度固定为正的闭子区间 $I_0\subset I$，记
$$
             m=\max_{q\in I_0}w(t(q)),\qquad n=1+\log(1/m) .
$$
对任何达到 $m$ 的时刻 $t_*$，有
$$
 \boxed{\begin{aligned}
          \Delta_{\log}^\pm(t_*)&\ge c n^{-3},\\
       \sup_{q\in I_0}
          |(\mathcal L_{\mathcal U})^k D(Y(t(q)))|
                     &\le C_k m\, n^{2k+2}\qquad(k=0,1,\ldots).
 \end{aligned}}                                                    \tag{2}
$$
$\mathcal L_{\mathcal U} f=Df\,\mathcal U$。每个固定阶选足够的严格空间余量即可，常数可依 $I_0$。因此在峰值时刻 $w(t_*)\le C\exp(-c(\Delta_{\log}^\pm(t_*))^{-1/3})$。在 $I_0$ 的严格内部，(2) 第二行可以相应改成 $n^{k+1}$。

## 不需要真实四阶可微性的一侧区间

取 $q_0\in I$，$t_0=t(q_0)$，$w_0=w(t_0)>0$，$\delta_0=\delta(t_0)$。由[同参比较 (4)](distance.md#相对传递和根的大小)，短区间上
$$
                  w+\|Y-\mathcal Z(s(t_0)+q-q_0)\|
                                                    \le C\delta_0 .
$$
数表范数取固定的较大参数。记 $b_j=(\mathcal L_{\mathcal U})^jD(Y)$，$0\le j\le3$。它们在整条真弧上全零，故在该区间有 $|b_j|\le C\delta_0$。用[参数方程 (5)](distance.md#相对传递和根的大小)及不同空间层上的全纯性，
$$
           (b_j)_q=b_{j+1}+O(w)\quad(j<3),\qquad
                      w_q=-\operatorname{sign}(v)b_0+O(w).
$$
只用一次链式微分，不对 $O(w)$ 再求导。逐式积分，得实三次多项式 $P(0)=w_0$，使
$$
  \big|w(t(q_0+\tau))-P(\tau)\big|
       \le C\left(\delta_0|\tau|^4+
                       \int_{[0,\tau]} w(t(q_0+u))\,|du|\right).
                                                                    \tag{3}
$$
$[0,\tau]$ 取两端之间的无向区间。令 $r=c_0(w_0/\delta_0)^{1/4}$，$c_0$ 固定充分小。对 $|x|\le1$ 写
$$
    W(x)=w(t(q_0+rx))/w_0,\qquad
                  p(x)=P(rx)/w_0=1+A x+B x^2+C_3 x^3 .
$$
因 $w_0\le C\delta_0$，可令 $r$ 处于任意预设小区间。对 (3) 用积分上盖再代回，得到
$$
     |W(x)-p(x)|\le
        \epsilon\big(1+|A x|+|B x^2|+|C_3 x^3|\big)                \tag{4}
$$
其中 $\epsilon$ 可任意预设为小常数。确实 $r^4\delta_0/w_0=c_0^4$，而积分项至多 $C r|x|\sup_{|y|\le |x|}W(y)$，先吸收即可。

设 $M_1=1+|A|+|B|+|C_3|$。用 $W\ge0$ 在 $\pm1,\pm1/2$ 的四个值，得
$$
 \begin{gathered}
     |A+C_3|\le1+B+\epsilon M_1,\qquad
     |A/2+C_3/8|\le 1+B/4+\epsilon M_1,\\
     |A|+|C_3|+\max(-B,0)\le C(1+\max(B,0)).
 \end{gathered}
$$
末式只用固定二乘二逆及吸收 $\epsilon M_1$。现选 $A x\ge0$ 的一侧。若 $B\le0$，各系数有界，小固定 $|x|\le c_1$ 即有 $W\ge1/2$。若 $B>0$，三次项对 $c_1$ 充分小时至多 $(1+B x^2)/8$，(4) 也同样占主项的小部分。故同样有 $W\ge1/2$。于是对某一侧有
$$
             w\ge w_0/2\qquad
        \text{在参数长度 }h=c_1 c_0(w_0/\delta_0)^{1/4}\text{ 内}.  \tag{5}
$$
这比要求两侧速度同时可比允许更长的一侧区间。

用[反射表的同参读数](distance.md#同一份磁场上的多尺度两点检验)，(5) 的首尾两枚 Gram 之差至少为 $c h$，耗时至多 $2h/w_0$。因此
$$
     \Delta_\theta^\pm(t_0)
              \ge c h(1+2h/w_0)^{-\theta}
              \ge c' w_0^{(1+3\theta)/4}\delta_0^{-(1-\theta)/4}.
$$
由 $\delta_0\le C\Delta_\theta^\pm(t_0)$ 得 (1)。对数版本先取
$w_0\le C(\Delta_{\log}^\pm)^5\log^4(e/w_0)$，再按 $w_0$ 是否小于 $(\Delta_{\log}^\pm)^5$ 分开即可。连续倍率检验足够，未要求 (5) 之内的速度有共同上界 $C w_0$。

## 峰值区间上的解析比较

取 $q_*\in I_0$ 为任一点。由[收敛的参数流](flow.md#一次损失的幂级数)，令 $Z^*(q)$ 为从 $Y(t(q_*))$ 出发的 $Z_q^*=\mathcal U(Z^*)$ 解。只要 $I_0$ 足够短，就在 $I_0$ 的共同复邻域有界全纯，仍留固定的数表参数余量。由[短段比较 (2)](selection.md#小长度比较)，在整个 $I_0$
$$
         \|Y(t(q))-Z^*(q)\|\le C m .
$$
确实在参数时间中误差是 $O(w)$，积分至多 $C m |I_0|$。令
$$
              F(q)=v(t(q_*))-\int_{q_*}^q D(Z^*(u))\,du .
$$
它在同一复邻域一致有界，而且在 $I_0$ 有
$$
           |F-v|\le C m,\qquad
        |F^{(k+1)}(q)+(\mathcal L_{\mathcal U})^kD(Y(t(q)))|
                                                 \le C_k m.        \tag{6}
$$
第二式通过全纯函数在两张相距 $O(m)$ 的表上比较得到，无须实际 $v(t(q))$ 有 $k+1$ 阶导数。

给出所需的实段估计。以半长作单位把 $I_0$ 写为 $[-1,1]$，$F$ 在更大的固定复圆盘内有共同上界，可预先缩短 $I_0$。截在次数 $N=\lceil C n\rceil$ 的中心 Taylor 多项式 $P_N$，固定稍小复圆盘上的尾至多 $m$，故任意固定阶实段导数误差至多 $C_k m$。而 $|P_N|\le C m$ 于实段。对 $|z|>1$ 用外圆最大值原理于
$$
                   z^{-N}P_N\big((z+1/z)/2\big)
$$
得模至多 $C m$。离实段距离至多 $c N^{-2}$ 的点均可用 $1\le|z|\le1+C'/N$ 表示，由二次方程的根式即得。故在这只小邻域 $|P_N|\le C''m$，Cauchy 估计给第 $j$ 阶导数 $C_j m n^{2j}$。严格内段中根式的导数有界，距离可换成 $c N^{-1}$，得到 $C_j m n^j$。合 (6) 即得 (2) 第二行。

在峰值点向区间内部至少可走半个区间的长度。$|v_q|\le C m n^2$ 由[参数速度方程 (5)](distance.md#相对传递和根的大小)与刚得的 $k=0$ 界给出，故可沿该方向走参数长度 $c/n^2$，始终有 $w\ge m/2$。这段的两端反射表距离至少 $c'/n^2$，时间至多 $C/(m n^2)$，其对数权分母至多 $C'n$。即得 (2) 首行。

(1)–(2) 不要求参照弧之外存在一份 CFT 截面。它们控制的是允许在同一格场中读一族倍率的距离。若只使用一个固定倍率范围，当前的严格配对只给[有限尺度的一阶上界](pair.md#配对和速度的解析读出)。即使全部峰都比上述多尺度距离的任意幂小，仍需排除任意慢而总长度不小的漂移。
