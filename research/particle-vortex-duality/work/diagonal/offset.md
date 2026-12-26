# 窗口校准的一阶有限部

**研究推导，待复核。** 沿用[增加粗化步数](crossover.md#相邻的中心)的记号。令 $D(d)$ 为[树规范累积行列式的有限部](../gauge/trace.md#粗格-bloch-坐标)，使用同一 $\kappa$。此处 $e$ 的幂表示物理电荷的幂。

## 结论

以 $k\ge0$、$\lambda_k=5^{-k}$、$e_k=e/\sqrt{\lambda_k}\le e_\circ$，$\Delta_{N,k}$ 如[反项差 (4)](crossover.md#相邻的中心)。则
$$
     \boxed{\quad
        \limsup_{N\to\infty}\left|\Delta_{N,k}
              -\frac{2e^2}{d}(1-\lambda_k)D(d)\right|
                   \le C_{\kappa,d}\,e^4(1+k).
       \quad}                                                       \tag{1}
$$
更一般地，保持 $N+k$ 为新层数，新终点用另一个充分小的固定 $b>0$。此时
$$
   \lambda=\frac{b}{5^k d},\qquad e'=\frac e{\sqrt\lambda},\qquad
   \Delta_{N,k,b}=\frac{2e^2}{\epsilon}
                 \big(\mu_{*,N+k}(e',b)-\mu_{*,N}(e,d)\big).
$$
假设两端的 $E=e\sqrt d$、$E'=e'\sqrt b=5^{k/2}E$ 都充分小。则 (1) 中主项换成
$$
                         \frac{2e^2}{d}\big(D(d)-5^{-k}D(b)\big).
                                                                    \tag{2}
$$
常数在 $b$ 的正紧区间共用。尤其对[近零质量的参考选择](crossover.md#结论)，
$$
      \boxed{\quad
          t^\diamond_e=4\kappa+\frac{2e^2}{d}D(d)
                                +O_{\kappa,d,e_\circ}(e^4(1+\ell)).
       \quad}                                                       \tag{3}
$$
该精度已与所选连续子列无关。下文给出余项只来自至多常数代价的前段和每个新增步至多常数的比较，未确定 $e^4\ell$ 的实际系数。

## 按步分开

先取两端都容许的同一细环面，细格体积 $V$，$L=5^N$，$g=e\sqrt\epsilon$，$L_j=5^j$，$r_j=g\sqrt{L_{j-1}}$。标记原、新系统为 $A,B$，输入数为 $\mu_A,\mu_B$。在前 $N$ 步，两边使用同一窗口及细单位，$x_0$ 分别为 $\epsilon,\lambda\epsilon$。新系统截到前 $N$ 步的同一数据下还可放入 $\mu_A$，记这份中间系统为 $I$。由[真空比较](range.md#闭合局部界)三套有共同轨道上界。特别
$$
                          |\mu_A-\mu_B|\le C/L                       \tag{4}
$$
由 $I,B$ 的第 $N$ 级提取系数有界及[射击下界](stability.md#变量和局部界)得到。取 $b$ 与 $d$ 之前已保证 $\max(d,5^{-k}b)$ 符合小量条件。

令 $\mathcal B_j^\sigma(c)$ 为第 $j$ 步在常细场 $F_c$ 的 $\mathrm{SS}$ 总和，$H_j^\sigma(c)$ 为同一步经典 Hessian。写
$$
 \begin{aligned}
 C_j^\sigma&=(2V)^{-1}[c^2]\log\det H_j^\sigma(c),\\
 R_j^\sigma&=V^{-1}[c^2]\mathcal B_j^\sigma(c)-C_j^\sigma .
 \end{aligned}
$$
由[一步实窗余项 (1)](window.md#结论)，$|R_j^\sigma|\le C g^2$。末层零提取给**等式**
$$
              \mu_\sigma=-\sum_{j\le N_\sigma}
                               (C_j^\sigma+R_j^\sigma),
                   \qquad N_A=N,\quad N_B=N+k,                      \tag{5}
$$
见[总和递推 (2)](counterterm.md#由局部相互作用限制二次系数)及[常背景抽取](range.md#闭合局部界)。这里只对 $A,B$ 使用零提取。单套的 $O(g^2)$ 误差不能在所有 $N$ 步直接相加。所需加强是
$$
                     \sum_{j=1}^N |R_j^A-R_j^B|\le C g^2 .          \tag{6}
$$

## 辅助窗上的实比较

取 $j\le N$，置 $u_j=L_j/L$。以 $z=L_j c$ 和辅助标签耦合 $w$ 为变量，沿用[一步复参数压强](window.md#复参数与统一无零盘)的 $b_P^\sigma(z,w)$。即能量的 $m$ 次标签项乘 $w^{m-2}$，相互作用的乘 $w^m$，标签窗口半径改成 $P$，$\mu,x_0,W$ 全部保持实际值。存在固定 $P_0,c_0,c_1>0$，在实矩形
$$
                   |z|\le c_0,\qquad |w|\le c_1 P^{-3},
                       \qquad P\ge P_0
$$
上一致有
$$
                      |b_P^A(z,w)-b_P^B(z,w)|\le C u_j .            \tag{7}
$$
这两个函数在放大固定倍的复双盘上一致有界。后一项是[窗口全纯界 (4)](window.md#复参数与统一无零盘)，先缩小 $c_0,c_1$。分两步证实比较。

1. $A,I$ 的比较。与[实差 (4)](range.md#单步实差)相比，常细场相同，所给常数据相差
   $O(\delta_j)$，$\delta_j=|\lambda^2-1|\epsilon^2 L_j^2\le C u_j^2$，见[常数据式](window.md#统一的一步输入)。这允许在[能量差 (3)](vacuum.md#一步经典能量与实积分)的每一步中仍用 $C\delta_j$ 的原界。把位移的 $r_j y$ 改成 $w y$，经典项的归一除数同样由 $r_j^2$ 改成 $w^2$，二阶 $y$ 导数中的因子恰抵消。实际零阶和一阶已消去，$w=0$ 按连续性读取。线性插值时标签二阶矩界仍由该处 (4) 给出。因此经典部分对每步前站的实对数差至多 $C\delta_j^{19/20}$。对位移相互作用，当前只需实 $y$ 上总值的比较。将 $I$ 的位移解数据交给 $A$ 后，与 $A$ 自己的位移数据相差 $O(\delta_j)$，每站总代价 $O(\delta_j)$。剩余同数据的差减去零标签值至多 $2D_{j-1}$，其中 $D_{j-1}$ 为[总作用实差](range.md#比较总作用)，由该页 (6) 至多 $C u_j^{8/5}$。辅助窗口满足 $|w|P\le c_1/P^2$，位移解仍在所用的实小球。三部分均为 $O(u_j)$。
2. $I,B$ 的比较。经典项和位移解相同。由 (4) 及[局部类质量差](stability.md#变量和局部界)，位移前后相互作用的差各至多 $C L_{j-1}/L$ 每站。实积分逐点比较即可。

此处 $w$ 只改变该步的显式位移和经典归一。身份 $b_{P_j}(z,r_j)=\mathcal B_j(z/L_j)/m_{j-1}$ 使用原锐窗 $P_j=K_{\rm win}^2(-\log r_j)^8$。

## 提取二次涨落系数

令 $\mathfrak b_2^\sigma(P)=[z^2 w^2]b_P^\sigma$。将 $w$ 的盘按 $P^{-3}$ 重标。在固定小复双盘上用 (7) 的实矩形小量，逐变量应用[实区间导数估计](range.md#单步实差)，每次取 $9/10$ 次幂。第一次所得导数在另一个复变量上仍有一致上界，由复 Cauchy 估计给出。故
$$
            |\mathfrak b_2^A(P)-\mathfrak b_2^B(P)|
                         \le C P^6 u_j^{81/100}.                     \tag{8}
$$
为避免 $P_j^6$ 依赖 $\ell$，取 $P=P_0'\sqrt{1+|\log u_j|}$。$P_0'$ 取足够大后，对所有充分大的 $\ell$ 一致有 $P_0\le P\le P_j$。由[倍增窗口估计](window.md#消掉窗口的对数幂)，从 $P$ 增至 $P_j$，每一套 $\mathfrak b_2$ 的改变量至多 $C e^{-cP^2}$。该处先在固定小 $z$ 盘得到 $w^2$ 系数界，再用 Cauchy 取 $z^2$ 系数。故 (8) 对原窗口改为
$$
            |\mathfrak b_2^A(P_j)-\mathfrak b_2^B(P_j)|
                            \le C u_j^{1/2}.
$$
同一展开给
$$
 R_j^\sigma
   =\frac{L_j^2}{L_{j-1}^3}
      \left[r_j^2\mathfrak b_2^\sigma(P_j)
              +O\big(e^{-cP_j^2}+r_j^4 P_j^{12}\big)\right].
$$
前因子乘 $r_j^2$ 恰为 $25g^2$，且
$\sum_{j\le N}(e^{-cP_j^2}/r_j^2+r_j^2P_j^{12})$ 以五倍级比求和一致有界。由此得到 (6)。

## 求出有限部

在 (5) 两套相减，前 $N$ 步的非高斯差由 (6) 控制，新增的 $k$ 步直接用 $|R_j^B|\le Cg^2$。于是
$$
   \mu_B-\mu_A=
              \sum_{j\le N} C_j^A-\sum_{j\le N+k} C_j^B
                  +O\big((1+k)g^2\big).                            \tag{9}
$$
先取共同容许环面的热力学极限，中心输入由[层唯一性](period.md)收敛。再用[行列式有限部 (1)](../gauge/trace.md)取 $N\to\infty$。两端首项 $(8\kappa+1)G_*$ 相消，每细站上的下一项分别为 $D(d)/L$ 和 $D(b)/(L5^k)$。乘 $2e^2/\epsilon$ 后得到 (1)–(2)，因 $g^2=e^2\epsilon$。这里 $e$ 固定时 $k$ 有限，余项常数却与 $k$ 无关。若 $k=\lfloor\log_5(e_\circ^2/e^2)\rfloor$，$5^{-k}=O_{e_\circ}(e^2)$，故 (3) 成立。

对任意共同子列，特别得到一段不需要知道 $t^\diamond_e$ 的充分范围
$$
               t\le 4\kappa+\frac{2e^2}{d}D(d)
                                 - C_{\kappa,d,e_\circ}\, e^4(1+\ell).
$$
在该范围内可应用[重标与正隙](crossover.md#结论)。若到右侧去掉最后误差项的参考值的距离远大于 $e^4(1+\ell)$，以该参考值取代 $t^\diamond_e$ 所得的 $\lambda$ 与原值之比趋一。没有把此充分范围的边界认作临界点。
