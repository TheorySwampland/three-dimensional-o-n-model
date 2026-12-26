# 固定最高点的两端矩阵直接读出磁质量谱

**研究推导，待复核。** 取[镜像公式](image.md)的三维最近邻零场自由 XY、$\beta_\chi$，沿 $R^{-\sigma}D_R\to0$ 的格距列工作。再取子列使规范二点位移测度收敛，记
$$
       C(dx)=c_0\delta_0(dx)+K(x)\,dx,\qquad
       K(x)=\int_{[0,\infty)}\frac{e^{-m|x|_2}}{4\pi|x|_2}\,d\nu(m).
$$
这是[磁谱 (4)](../../non-gaussianity/spectrum/rank.md)把质量平方开方后的写法。$\int (1+m^2)^{-1}\,d\nu(m)<\infty$。

## 唯一取峰

对全格普通桥的每个步列选出访问集中第一坐标最高的一个点 $Z$，要求平移协变，且反读路径不改选点。可以在最高层按两个切向整数坐标取词典序最大点，或在最高层的不同访问点中均匀抽一个。允许更一般的随机选择，只要每个步列的选点律满足上述条件。置
$$
       P_{xy}=\mu_{xy}\{Z=0\},\qquad
       \ell_{R,L,f}(x)=\mathbf1_{\{|x'|_\infty\le LR\}} f(-x_1/R),
       \quad x'=(x_2,x_3).
$$
取 $f,h\in C_c^\infty((0,\infty))$，记
$$
       B_{R,L}(f,h)=
          \frac{1}{R^3 a_R}\sum_{x,y}\ell_{R,L,f}(x)P_{xy}
                                              \ell_{R,L,h}(y).
$$
则有
$$
 \boxed{\quad
  \lim_{L\to\infty}\limsup_R
       \left| B_{R,L}(f,h)
         -\int_{[0,\infty)} \mathcal L f(m)\mathcal L h(m)\,d\nu(m)
       \right|=0,\qquad
      \mathcal Lf(m)=\int_0^\infty e^{-mt}f(t)\,dt .
 \quad}                                                             \tag{1}
$$
两个端点窗都在**同一张**固定峰矩阵上。无需知道峰点的切向联合密度，也无需切向无限层和在原格绝对收敛。

## 先只取最高层

对 $t,s\ge1$，$w\in\mathbb Z^2$ 写 $x=(-t,0)$，$y=(-s,w)$，
$$
    U_{ts}(w)=\mu_{xy}\{\max_{z\in M}z_1\ge0\},\qquad
    J_{ts}(w)=\mu_{xy}\{\max_{z\in M}z_1=0\}.
$$
同时平移两点得到 $J_{ts}=U_{ts}-U_{t+1,s+1}$。当 $t/R,s/R$ 在固定正紧区间，$|w|_\infty\le TR$，有
$$
      0\le U_{ts}(w)\le G((t+s,w)),\qquad
      U_{ts}(w)/a_R=K((t+s,w)/R)+o(1)                                \tag{2}
$$
其中第二式先限 $|x-y|\ge\eta R$，由[单面镜像 (1)–(2)](image.md)；第一式允许重合，故在 $t,s,w$ 的有界密度平均中也可用第二式，短距离体积代价为 $O(\eta^3)$。

先不限制峰在最高层上的切向位置。对固定 $T>0$ 记
$$
     A_{R,T}=\frac{1}{R^3a_R}
        \sum_{t,s\ge1,\ |w|_\infty\le TR} f(t/R) h(s/R) J_{ts}(w).
$$
以 $f_t,h_s$ 记两个格点取样。对 $J$ 的同时平移差分作分部求和，右端把 $f_t h_s J_{ts}$ 换成
$(f_t h_s-f_{t-1}h_{s-1})U_{ts}$。这就得到必要的一次 $R^{-1}$，无需在 (2) 中微分误差。由 (2) 及普通积分分部，
$$
 \lim_R A_{R,T}
 =\iint f(t)h(s)\int_{|w|_\infty\le T}
          [-2\partial_l K(l,w)]_{l=t+s}\,dw\,dt\,ds .              \tag{3}
$$
导数取第一坐标。被积核非负。对 $l>0$，极坐标给
$$
       \int_{\mathbb R^2}
          -2\partial_l\frac{e^{-m\sqrt{l^2+|w|_2^2}}}
                              {4\pi\sqrt{l^2+|w|_2^2}}\,dw=e^{-ml}.
$$
直接积分导数也对 $m=0$ 成立。因而令 $T\to\infty$，(3) 恰给 (1) 中的谱积分。接触项未进入 (2) 的镜像核。

## 最高点的切向截断

先令 $f,h\ge0$。在 $B_{R,L}$ 中将每个第一端点的切向坐标移到零，第二端点的新切向坐标为 $w$。原来的共同平移参数正好选定一枚峰位置。对固定 $t,s,w$，求和后每条路径只计一次，保留条件为
$$
             |Z'|_\infty\le LR,\qquad |w-Z'|_\infty\le LR .
$$
因此 $B_{R,L}\le A_{R,2L}$。另一方面取固定 $T$，$L>4T+4$。对 $|w|_\infty\le TR$，遗漏的峰必有 $|Z'|_\infty>(L-T)R$。固定 $w$ 和 $s-t$，将两端同时沿法向平移使第一端位于原点。不同 $t$ 对应**互不相交**的最高层事件。故这些遗漏项对 $t$ 的总质量至多为从 $0$ 到 $(t-s,w)$ 的桥碰到四张切向远面的质量，按[触面上界 (2)](image.md#不损失的方向)和[滑动红外](../../infrared/scale.md)，至多 $C a_R/L$。$w,s-t$ 共有 $O_{T,f,h}(R^3)$ 种选择。因而
$$
              A_{R,T}-C_{T,f,h}/L\le B_{R,L}\le A_{R,2L}.
$$
先取 $R$，再取 $L$，最后令 $T\to\infty$，即得 (1)。一般实测试用线性组合。

## 一个两端的充分条件

只需有一种上述取峰规则，使矩阵 $P_{xy}$ 在任意有限个负半空间点上至多有一个正特征值，即可推出
$$
                     |\operatorname{supp}\nu|\le1 .                  \tag{4}
$$
更弱地，仅需对一枚非负非零法向窗 $f$ 与其固定正位移 $h(t)=f(t-c)$，$c>0$，有
$$
 \limsup_{L\to\infty}\limsup_R
    [B_{R,L}(f,f) B_{R,L}(h,h)-B_{R,L}(f,h)^2]\le0 .
$$
由 (1)，极限是 $1,e^{-cm}$ 对正测度 $|\mathcal L f|^2d\nu$ 的 Gram 行列式。严格单调性即给 (4)。若对谱另知 $C(Q_t)\to\infty$ 于 $t\to\infty$，则在此充分条件下必须有零质量原子且只有它；是否另有接触项需再判别。

充分条件尚未由[未加避域的单访矩阵](../../xy-threshold/fusion.md#从弱极限读同一臂)推出。词典序取峰的 $P$ 是同时要求访问零点并避开词典序在零以上的所有点。把避开事件去掉后虽有相应惯性界，逐项限制或在随机削弱图上取平均未必保存此界。

事实上[避点核反例 (1)](../../non-gaussianity/extension/transverse.md)排除了任意有限铁磁图、任意预先避域的一般性证明。该文取 $B=I\sqcup\{s\}$，在留于 $B$ 的链中要求经过 $s$。相应矩阵在 $I$ 上是 $U^B-U^I$，在 $s$ 所在行列是 $U^B$。对 $s$ 作 Schur 补，该文 (1) 正给出余矩阵还有正方向。因此这里需要真正使用临界格点、选峰约定或层窗平均。
